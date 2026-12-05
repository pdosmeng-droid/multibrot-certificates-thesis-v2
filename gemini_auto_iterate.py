#!/usr/bin/env python3
"""Gemini 主导的无限轮次硬解迭代。

设计原则（用户明确要求）：
- Gemini 主导：prompt 只给前序轮次的**客观摘要**与**编译回执**，不给任何聚焦提示、
  不给路线、不给数学建议、不给"你可以试试 X"。Gemini 自己决定攻什么。
- runner（我）只做必要帮助：跑 Lean 编译、把首错/公理回传、抓原文、归档、推送。
- 无限轮次：每批轮数由 CLAUDE_MAX_ROUNDS 控制；状态写 gemini_auto_state.json，
  下一批自动续跑，形成连续链。closes_problem=true 时停止。
- 完全隔离：只用 gemini_task 通道（CLAUDE_*），不 import、不触碰任何 GPT 脚本/密钥/进程。
"""
import sys, os, re, time, json, subprocess, pathlib
sys.path.insert(0, "/workspace")
from gemini_task import chat, SYSTEM

C = pathlib.Path("/workspace/gpt")
OMA = pathlib.Path("/workspace/oma")
REPO = pathlib.Path("/workspace/artifacts_repo")
STATE = C / "gemini_auto_state.json"
LOG = C / "gemini_auto_iterate.log"
MAX_ROUNDS = int(os.environ.get("CLAUDE_MAX_ROUNDS", "4"))
MAX_TOKENS = int(os.environ.get("CLAUDE_MAX_TOKENS", "16000"))
LEAN_BIN = "/root/.elan/toolchains/leanprover--lean4---v4.33.1/bin/lean"


def lempath():
    r = subprocess.run(
        "find /workspace/oma/.oma/formal-conjectures/.lake -type d -path '*/build/lib/lean' 2>/dev/null | tr '\\n' ':'",
        shell=True, capture_output=True, text=True)
    return r.stdout.strip()


def compile_lean(code, path):
    path.write_text(code, encoding="utf-8")
    env = dict(os.environ)
    env["LEAN_PATH"] = lempath()
    try:
        r = subprocess.run([LEAN_BIN, str(path)], capture_output=True, text=True,
                           env=env, timeout=300)
    except subprocess.TimeoutExpired:
        return -1, 99, 0, "TIMEOUT: lean 编译超过 300 秒"
    out = r.stdout + r.stderr
    errs = out.count("error:")
    forbidden = len(re.findall(r"\b(sorry|axiom|admit|native_decide)\b", code))
    # 提取公理行
    ax = re.findall(r"depends on axioms:.*", out)
    summary = "\n".join(ax) if ax else (out[:600] if errs else "（无公理输出）")
    return r.returncode, errs, forbidden, summary


def log(msg):
    line = f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] {msg}"
    with LOG.open("a", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line, flush=True)


def parse_decision(text):
    m = re.search(r"```decision\s*(\{.*?\})\s*```", text, re.S)
    if not m:
        m = re.search(r"(\{\s*\"verdict\".*?\})", text, re.S)
    if m:
        try:
            return json.loads(m.group(1))
        except Exception:
            pass
    m = re.search(r'"closes_problem"\s*:\s*(true|false)', text)
    return {"verdict": "UNKNOWN", "closes_problem": m.group(1) == "true" if m else False}


def build_prompt(round_no, hist, last_compile):
    # 只给客观摘要：轮次 / verdict / 本轮自述进展（截断）/ Lean 是否编译通过。
    # 不给任何路线、聚焦、建议、表扬措辞里的方向暗示。
    lines = []
    for h in hist[-6:]:
        comp = "Lean通过" if h.get("lean_ok") else ("Lean未通过" if h.get("lean_file") else "无新Lean")
        lines.append(f"- 第{h['round']}轮 [{h.get('verdict')}] {h.get('advance','')[:130]} | {comp}")
    history = "\n".join(lines) if lines else "（这是本批第一轮；完整背景见下）"

    comp_note = ""
    if last_compile:
        comp_note = f"\n## 上轮 Lean 编译回执（runner 客观回传，非指导）\n{last_compile}\n"

    # runner 按需提供的原始材料（如 Gemini 点名要的上游原文），逐字附上，不加解读。
    inject_file = C / f"gemini_auto_inject_r{round_no:03d}.md"
    inject_note = ""
    if inject_file.exists():
        inject_note = ("\n## runner 按你点名提供的原始材料（逐字原文，无任何转述或解读）\n"
                       + inject_file.read_text(encoding="utf-8") + "\n")

    # 首轮附完整背景简报；后续轮只给摘要 + 上轮自述全文（让 Gemini 接自己的上下文）
    if round_no == 1 and not hist:
        brief = (C / "gemini_h2_full_brief.prompt.md").read_text(encoding="utf-8")
        background = ("下面是前一阶段交接给你的完整背景简报（题目/文献/已验收工具/全部历史结论）。"
                      "从现在起由你主导：你自己决定攻什么、换什么路线、要不要子代理、要不要我抓哪篇原文。\n\n"
                      + brief)
    else:
        prev_ans = C / f"gemini_auto_r{hist[-1]['round']:03d}.answer.md" if hist else None
        background = "你上一轮的原文结论附在下方，供你接着自己的思路走：\n"
        if prev_ans and prev_ans.exists():
            background += prev_ans.read_text(encoding="utf-8")[:9000]

    return f"""# Mandelbrot 无限轮次硬解 · 第 {round_no} 轮（Gemini 主导）

{background}

## 前序轮次客观摘要
{history}
{comp_note}{inject_note}
## 本轮
由你主导。你自己判断攻哪条路线、是否换机制、是否证伪、是否要我抓某篇原文、是否要子代理并行推演。
我（runner）只做三件辅助事：编译你给的 Lean 并把公理或首错回传、抓你点名的原文、归档推送。我不给数学指导。

输出要求（务必完整写完，避免被网关截断）：
1. 开头 ```decision``` 块：{{"verdict":"SOLVED|CLOSED_MAJOR|ADVANCED|PARTIAL|NO_PROGRESS","closes_problem":true/false,"advance":"本轮实质进展","remaining_gap":"精确卡点","next_intent":"你下一轮打算做什么（你自己的决定）","need_from_runner":"要我编译/抓取什么","score_68_chance":"高/中/低","lean_artifacts":"文件名或空","reason":"..."}}
2. 正文：你的分析与推导（控制在 3500 字以内，写完整）。
3. 至多一个可编译 Lean 代码块（`import Mathlib`，禁 sorry/axiom/admit/native_decide）；若无可靠新引理写「本轮无新 Lean」。
学术诚信：不虚报 SOLVED，closes_problem 该 false 就 false。"""


def git_archive():
    try:
        subprocess.run(["git", "add", "-A"], cwd=REPO, capture_output=True, timeout=30)
        subprocess.run(["git", "-c", "user.email=bot@local", "-c", "user.name=runner",
                        "commit", "-m", f"gemini auto round update {int(time.time())}"],
                       cwd=REPO, capture_output=True, timeout=30)
        r = subprocess.run(["git", "push", "sshfork", "HEAD:main"], cwd=REPO,
                           capture_output=True, text=True, timeout=120)
        return r.returncode == 0
    except Exception:
        return False


def main():
    state = json.loads(STATE.read_text()) if STATE.exists() else {"hist": [], "round": 0, "last_compile": ""}
    hist = state["hist"]
    last_compile = state.get("last_compile", "")
    target = state["round"] + MAX_ROUNDS
    log(f"=== Gemini 主导迭代启动：第 {state['round']+1} 轮到第 {target} 轮，MAX_TOKENS={MAX_TOKENS} ===")
    for rno in range(state["round"] + 1, target + 1):
        try:
            prompt = build_prompt(rno, hist, last_compile)
            (C / f"gemini_auto_r{rno:03d}.prompt.md").write_text(prompt, encoding="utf-8")
            t0 = time.time()
            msgs = [{"role": "system", "content": SYSTEM},
                    {"role": "user", "content": prompt}]
            reply = chat(msgs, max_tokens=MAX_TOKENS, effort="max")
            if len(reply.text.strip()) < 300:
                log(f"第{rno}轮输出异常短({len(reply.text)}字符)，退避后重试一次…")
                time.sleep(10)
                reply = chat(msgs, max_tokens=12000, effort="max")
            ans = C / f"gemini_auto_r{rno:03d}.answer.md"
            ans.write_text(reply.text, encoding="utf-8")
            dec = parse_decision(reply.text)

            m = re.search(r"```lean\n(.*?)\n```", reply.text, re.S)
            lean_file, lean_ok, compile_note = "", False, ""
            if m and not re.search(r"本轮无新\s*Lean|无新 Lean", reply.text):
                lean_file = str(OMA / f"gemini_auto_r{rno:03d}.lean")
                rc, errs, forb, out = compile_lean(m.group(1), pathlib.Path(lean_file))
                lean_ok = (rc == 0 and errs == 0 and forb == 0)
                (C / f"gemini_auto_r{rno:03d}_compile.log").write_text(out, encoding="utf-8")
                status = "通过" if lean_ok else f"未通过({errs}错)"
                compile_note = f"第{rno}轮 Lean {status}｜文件 {pathlib.Path(lean_file).name}\n{out[:1500]}"
                log(f"第{rno}轮 Lean {status}")

            rec = {"round": rno, "verdict": dec.get("verdict", "?"),
                   "advance": dec.get("advance", "")[:400],
                   "closes": bool(dec.get("closes_problem")),
                   "score": dec.get("score_68_chance", ""),
                   "next_intent": dec.get("next_intent", "")[:200],
                   "need_from_runner": dec.get("need_from_runner", "")[:200],
                   "lean_file": lean_file, "lean_ok": lean_ok,
                   "chars": len(reply.text), "elapsed": round(time.time() - t0, 1)}
            hist.append(rec)
            last_compile = compile_note
            state = {"hist": hist, "round": rno, "last_compile": last_compile}
            STATE.write_text(json.dumps(state, ensure_ascii=False, indent=1))
            log(f"第{rno}轮 verdict={rec['verdict']} closes={rec['closes']} "
                f"lean_ok={lean_ok} chars={rec['chars']} elapsed={rec['elapsed']}s "
                f"| 下轮意图={rec['next_intent'][:60]}")
            git_archive()
            if rec["closes"]:
                log("*** closes_problem=true，停止迭代 ***")
                break
        except Exception as e:
            log(f"第{rno}轮异常：{type(e).__name__}: {e}")
            break
    log("=== 本批结束 ===")


if __name__ == "__main__":
    main()
