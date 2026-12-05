#!/usr/bin/env python3
"""Claude opus 5.5 (xhigh) 终审：以复动力分析方向专家 + 研究生毕业论文标准，
对 Phase1 §4-§7 四块最终产出（已经过 GPT↔Gemini 双向闭环定稿）做独立专家终审。

复用 solver.llm.chat 的流式逻辑，运行时把 CLAUDE_* 映射到 GPT_* 环境变量。
每块单独一个请求（xhigh + 不限 tokens），降低长思考截断风险。runner 不裁决数学。
支持 resume（已有 review 文件跳过）。
"""
import os, sys, re, json, time, traceback
from pathlib import Path

W = Path("/workspace")
# 先加载 Claude 配置，再映射到 llm.py 读取的 GPT_* 变量
for line in (W / "oma_secrets" / "env.claude").read_text().splitlines():
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        os.environ[k] = v
os.environ["GPT_BASE_URL"] = os.environ["CLAUDE_BASE_URL"]
os.environ["GPT_API_KEY"] = os.environ["CLAUDE_API_KEY"]
os.environ["GPT_MODEL"] = os.environ["CLAUDE_MODEL"]
os.environ["GPT_REASONING_EFFORT"] = os.environ["CLAUDE_REASONING_EFFORT"]
os.environ["GPT_STREAM"] = "true"
os.environ["GPT_TIMEOUT_SEC"] = "900"

sys.path.insert(0, "/workspace/goldbach-solver")
from solver.llm import chat

G = W / "gpt_review" / "phase1"
OUT = W / "claude_review"
OUT.mkdir(exist_ok=True)

TAGS = {5: "phase1_result5", 6: "phase1_result6", 7: "phase1_result7", 8: "phase1_result8"}
SEC = {5: "4", 6: "5", 7: "6", 8: "7"}
TOPIC = {
    5: "残量—距离界改进（显式无路径界、C_q^* 松弛链、加权面积估计、低周期数值夹界）",
    6: "统一定理（存在/唯一/精确周期/身份/误差的五步认证、三值判决语义、正确性与终止）",
    7: "计算实验方案（q=3 兔形/airplane 代数标签、独立 ground truth、严格误差接受/拒绝、对照基准）",
    8: "Lean 形式化映射（定理—声明映射、覆盖审计、原创优先、公理政策）",
}

SYSTEM = (
    "你是一位复动力系统与分析方向的资深教授，正在以「该方向研究生毕业论文」的严格标准担任外部终审专家。"
    "你的职责是独立、挑剔地审议下列各节最终稿，指出数学错误、论证缺口、表述不严谨、诚信边界问题与可改进之处。"
    "纪律：\n"
    "- 以数学事实为准；不得编造文献、定理或编译结果；区分「已证」「条件性」「数值证据」「开放问题」。\n"
    "- 以毕业论文水准要求：定义清楚、定理陈述完整、证明无循环、常数/指数有依据、符号一致、边界诚实。\n"
    "- 若某节确实达到可答辩水准且无实质问题，就明确给出 PASS，不要为显得严格而制造问题。\n"
    "- 不修改任何文件，只输出审议意见。"
)


def extract_json(text):
    for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict): return o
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
                        if isinstance(o, dict): return o
                    except Exception:
                        pass
                    break
        s = text.find("{", s + 1)
    return None


def build_prompt(n):
    t = (G / f"gpt_p1_task{n}.answer.md").read_text(encoding="utf-8")
    ans = re.search(r"```" + TAGS[n] + r"\n(.*?)\n```", t, re.S).group(1)
    return (
        f"# 终审任务：Phase 1 §{SEC[n]}（任务{n}）— {TOPIC[n]}\n\n"
        f"{SYSTEM}\n\n"
        "## 审议维度（逐项给结论）\n"
        "1. **数学正确性**：定义/定理陈述是否完整准确；证明有无缺口、循环、符号不一致；常数与指数是否有依据。\n"
        "2. **毕业论文水准**：作为该方向硕士/博士论文的一节，是否达到可答辩的严谨度；哪些地方需要补证明、补条件或改写。\n"
        "3. **诚信边界**：是否把条件性说成无条件、数值证据说成已证、预计说成实测、虚构引用或编译结果。\n"
        "4. **可改进项**：在不违反上述前提下，提升严谨性/可读性的具体建议。\n\n"
        "## 严格输出格式\n"
        f"最后输出一个 ```claude_review{n} ... ``` fenced block，内含 JSON：\n"
        '{"verdict":"PASS|MINOR_REVISION|MAJOR_REVISION|REJECT","math_errors":["位置:问题:修正建议",...],'
        '"thesis_level_gaps":["问题:为什么达不到论文标准:如何补",...],'
        '"integrity_issues":[...],"improvements":[...],"must_fix":[...],'
        '"summary":"总体审议意见（作为答辩委员的评语）"}\n'
        "用中文。宁缺毋滥：没有实质问题就 PASS 并只在 improvements 里给非必须建议。"
        "本节为最终定稿文本（已过 GPT↔Gemini 复核闭环），请基于它审议。\n\n"
        "## 待审议文本（逐字）\n" + ans
    )


def call(n):
    rp = OUT / f"claude_review{n}.answer.md"
    if rp.exists() and extract_json(rp.read_text(encoding="utf-8")):
        print(f"  [skip review{n}] exists", flush=True)
        return True
    prompt = build_prompt(n)
    for k in range(1, 3):
        t0 = time.time()
        try:
            r = chat([{"role": "user", "content": prompt}], effort="xhigh", max_tokens=None, log=True)
            dt = round(time.time() - t0, 1)
            tok = int((r.usage or {}).get("completion_tokens") or 0)
            obj = extract_json(r.text)
            (OUT / f"claude_review{n}.raw.md").write_text(r.text, encoding="utf-8")
            ok = bool(obj and obj.get("verdict"))
            print(f"  [review{n}] try{k} {dt}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={ok}", flush=True)
            if ok:
                rp.write_text(r.text, encoding="utf-8")
                return True
            else:
                print(f"    !! no verdict block, head={r.text[:300]!r}", flush=True)
        except Exception as e:
            print(f"  [review{n}] try{k} EXC {type(e).__name__}: {e}", flush=True)
    return False


if __name__ == "__main__":
    only = sys.argv[1] if len(sys.argv) > 1 else "all"
    todo = [5,6,7,8] if only == "all" else [int(only)]
    res = {}
    for n in todo:
        try: res[n] = call(n)
        except Exception: traceback.print_exc(); res[n] = False
    print("\nSUMMARY:", json.dumps(res, ensure_ascii=False), flush=True)
