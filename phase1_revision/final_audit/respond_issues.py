#!/usr/bin/env python3
"""把终审问题回传给作者/维护者：MATH->GPT, REPO->Gemini。

每条问题单请求、抗截断。输出 decision=IMPROVE|ACCEPT|CONTEST：
  - MATH 交 GPT：IMPROVE=接受并给出修正文本，CONTEST=抗辩（须给数学理由）
  - REPO 交 Gemini：ACCEPT=接受并给出修正文本/方案，CONTEST=抗辩（须给理由）

用法: python3 respond_issues.py math | repo
"""
import os, sys, re, json, time, traceback
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"
REPO = W / "artifacts_repo" / "mandelbrot"


def load_cfg(envfile, prefix):
    cfg = {}
    for line in (W / "oma_secrets" / envfile).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            cfg[k.strip()] = v.strip()
    return cfg


def setup_channel(kind):
    """设置 llm.py 需要的 GPT_* 环境变量，返回模型显示名。"""
    for k in list(os.environ):
        if k.startswith("GPT_"):
            del os.environ[k]
    if kind == "math":
        cfg = load_cfg("env.gpt_new", "GPT")
        # 官key 渠道 503，用无前缀同模型渠道（同模型同 xhigh，非降级）
        os.environ["GPT_BASE_URL"] = cfg["GPT_BASE_URL"]
        os.environ["GPT_API_KEY"] = cfg["GPT_API_KEY"]
        os.environ["GPT_MODEL"] = "gpt-6.2-astra"
        os.environ["GPT_REASONING_EFFORT"] = "xhigh"
        return "GPT/gpt-6.2-astra/xhigh"
    elif kind == "repo":
        cfg = load_cfg("gemini_env", "GEMINI")
        base = cfg["GEMINI_BASE_URL"].rstrip("/")
        if not base.endswith("/v1"):
            base += "/v1"
        os.environ["GPT_BASE_URL"] = base
        os.environ["GPT_API_KEY"] = cfg["GEMINI_API_KEY"]
        os.environ["GPT_MODEL"] = cfg["GEMINI_MODEL"]
        os.environ["GPT_REASONING_EFFORT"] = cfg["GEMINI_REASONING"]  # max
        return "Gemini/" + cfg["GEMINI_MODEL"] + "/max"
    raise ValueError(kind)


sys.path.insert(0, "/workspace/goldbach-solver")
from solver.llm import chat

SYSTEM_MATH = (
    "你是该论文的作者（数学作者）。一位复动力方向资深教授以研究生毕业论文标准对全仓库做了终审，"
    "提出下列 MATH 类问题。请逐条回应：\n"
    "- 若问题成立：decision=IMPROVE，并给出可直接替换进定稿的完整修正文本（保持数学正确、常数/指数不变，"
    "若确需改正数学则明确指出并给出正确结论与依据）。\n"
    "- 若问题不成立（终审误读/过度要求）：decision=CONTEST，给出严谨的数学抗辩理由，"
    "说明为何现有表述正确或该要求超出合理范围。\n"
    "纪律：以数学事实为准，不编造文献/定理/编译结果；不迎合终审，也不无谓抗辩。"
)

SYSTEM_REPO = (
    "你是该公开仓库的维护者。一位复动力方向资深教授以研究生毕业论文标准对全仓库做了终审，"
    "提出下列 REPO 类问题（仓库组织、README 描述、状态表述、中英一致性、链接、文件索引、PDF、体例、可复现性）。"
    "请逐条回应：\n"
    "- 若问题成立：decision=ACCEPT，给出可直接应用的修正文本或明确的执行方案（指明文件与改法）。\n"
    "- 若问题不成立：decision=CONTEST，给出理由说明为何现有仓库状态是合理/正确的。\n"
    "纪律：只处理仓库工程层面，不改动数学结论；不迎合终审，也不无谓抗辩。"
)


def extract_json(text):
    for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict) and "decision" in o:
                return o
        except Exception:
            pass
    s = text.find("{")
    while s != -1:
        d = 0
        for i in range(s, len(text)):
            if text[i] == "{": d += 1
            elif text[i] == "}":
                d -= 1
                if d == 0:
                    try:
                        o = json.loads(text[s:i+1])
                        if isinstance(o, dict) and "decision" in o:
                            return o
                    except Exception:
                        pass
                    break
        s = text.find("{", s + 1)
    return None


def build_context(item):
    """给响应者提供问题所在的当前上下文片段（按 location 猜测文件）。"""
    loc = item.get("location", "")
    hints = []
    m = re.search(r"(residue_distance_improvement|unified_certificate|experiment_report|formalization_matrix|proof_audit|README(?:\.en)?|axiom_audit|\w+\.lean)", loc)
    if m:
        fn = m.group(1)
        candidates = []
        if fn.startswith("README"):
            candidates = [REPO / (fn if fn.endswith(".md") else fn + ".md")]
        elif fn == "proof_audit":
            candidates = [REPO / "phase0_revision" / "proof_audit.md"]
        elif fn == "axiom_audit":
            candidates = [REPO / "phase0_revision" / "axiom_audit.txt"]
        elif fn.endswith(".lean"):
            candidates = [REPO / fn, REPO / "phase0_revision" / fn]
        else:
            candidates = [REPO / "phase1_revision" / (fn + ".md")]
        for c in candidates:
            if c.exists():
                txt = c.read_text(encoding="utf-8")
                hints.append(f"----- 相关文件 {c.name}（前 6000 字）-----\n{txt[:6000]}")
                break
    return "\n\n".join(hints)


def process(kind):
    channel = setup_channel(kind)
    subdir = FB / ("gpt_math" if kind == "math" else "gemini_repo")
    todo = json.loads((subdir / "todo.json").read_text(encoding="utf-8"))
    system = SYSTEM_MATH if kind == "math" else SYSTEM_REPO
    # 全局上下文：REPO 分支注入 Gemini 此前通读仓库产出的认知档案；
    # MATH 分支注入统一符号表，确保记号一致。
    global_ctx = ""
    if kind == "repo":
        mf = FB / "gemini_repo" / "repo_manifest.md"
        if mf.exists():
            global_ctx = ("## 仓库全局认知档案（你此前已整体通读本 public 仓库并确认，供你判断接受/抗辩的事实基础）\n"
                          + mf.read_text(encoding="utf-8") + "\n\n")
    else:
        nt = REPO / "phase1_revision" / "claude_review" / "landing" / "notation.md"
        if nt.exists():
            global_ctx = ("## 全稿统一符号表（定稿强制约定，改写时须遵守）\n"
                          + nt.read_text(encoding="utf-8")[:6000] + "\n\n")
    results = []
    for item in todo:
        iid = item["id"]
        rp = subdir / f"{iid}.json"
        if rp.exists():
            try:
                o = json.loads(rp.read_text(encoding="utf-8"))
                if "decision" in o:
                    print(f"[skip {iid}]", flush=True)
                    results.append(o)
                    continue
            except Exception:
                pass
        ctx = build_context(item)
        prompt = (
            system + "\n\n"
            + global_ctx
            + "## 待回应问题\n" + json.dumps(item, ensure_ascii=False, indent=2) + "\n\n"
            "## 当前上下文（供核对，可能截断）\n" + (ctx if ctx else "（无自动定位到上下文，请基于问题描述判断）") + "\n\n"
            "## 输出格式\n"
            "只输出一个 ```response ... ``` fenced block，内含 JSON：\n"
            '{"id":"' + iid + '","decision":"IMPROVE|ACCEPT|CONTEST",'
            '"text":"<若接受：可直接替换/应用的完整文本或执行方案；若抗辩：留空>",'
            '"reason":"<理由；IMPROVE/ACCEPT 简述改法，CONTEST 给严谨抗辩>"}\n'
            "MATH 用 IMPROVE/CONTEST，REPO 用 ACCEPT/CONTEST（请严格用对应词）。用中文，务必收尾。"
        )
        ok = False
        for attempt in range(1, 3):
            t0 = time.time()
            try:
                r = chat([{"role": "user", "content": prompt}], effort=os.environ["GPT_REASONING_EFFORT"],
                         max_tokens=None, log=True)
                dt = round(time.time() - t0, 1)
                tok = int((r.usage or {}).get("completion_tokens") or 0)
                obj = extract_json(r.text)
                (subdir / f"{iid}.raw.md").write_text(r.text, encoding="utf-8")
                good = bool(obj and obj.get("decision") in ("IMPROVE", "ACCEPT", "CONTEST"))
                print(f"[{channel}] [{iid}] try{attempt} {dt}s ttfb={r.ttfb}s tok={tok} "
                      f"chars={len(r.text)} parsed={good} decision={obj.get('decision') if obj else '?'}", flush=True)
                if good:
                    obj["id"] = iid
                    rp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
                    results.append(obj)
                    ok = True
                    break
            except Exception as e:
                print(f"[{iid}] try{attempt} EXC {type(e).__name__}: {e}", flush=True)
        if not ok:
            results.append({"id": iid, "decision": "FAILED", "text": "", "reason": "两次调用未产出合法响应"})
    (subdir / "responses.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    dec = {}
    for r in results:
        dec[r.get("decision", "?")] = dec.get(r.get("decision", "?"), 0) + 1
    print("\nDONE", kind, "decisions:", json.dumps(dec, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    kind = sys.argv[1] if len(sys.argv) > 1 else "math"
    process(kind)
