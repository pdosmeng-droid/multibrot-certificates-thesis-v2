#!/usr/bin/env python3
"""Claude opus 5.5 (xhigh) 全文终审：把整份仓库定稿（README 综述 + 四块交付 + 诚实边界
+ GPT 改善补丁摘要 + 数值认证）作为一份毕业论文通读，提出全局性审议意见。

有问题 -> 发回 GPT 改善；无问题 -> 交由 Gemini 完善 public 仓库。runner 不裁决。
"""
import os, sys, re, json, time, traceback
from pathlib import Path

W = Path("/workspace")
for line in (W / "oma_secrets" / "env.claude").read_text().splitlines():
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1); os.environ[k] = v
os.environ["GPT_BASE_URL"] = os.environ["CLAUDE_BASE_URL"]
os.environ["GPT_API_KEY"] = os.environ["CLAUDE_API_KEY"]
os.environ["GPT_MODEL"] = os.environ["CLAUDE_MODEL"]
os.environ["GPT_REASONING_EFFORT"] = os.environ["CLAUDE_REASONING_EFFORT"]
os.environ["GPT_STREAM"] = "true"; os.environ["GPT_TIMEOUT_SEC"] = "900"
sys.path.insert(0, "/workspace/goldbach-solver")
from solver.llm import chat

REPO = W / "artifacts_repo" / "mandelbrot"
CR = W / "claude_review"
OUT = CR / "fulltext"
OUT.mkdir(exist_ok=True)


def extract_json(text):
    for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict): return o
        except Exception: pass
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
                    except Exception: pass
                    break
        s = text.find("{", s+1)
    return None


def build_fulltext():
    """拼装全文终审材料：README 综述 + 四块交付摘要 + GPT 改善对账 + 数值认证。"""
    parts = []
    readme = (REPO / "README.md").read_text(encoding="utf-8")
    # 只取综述主体（前 3 节 + 诚实边界），文件清单表格保留
    parts.append("========== 仓库权威 README（综述与定档说明）==========\n" + readme)

    # 四块交付的字段值（完整但控制单块长度）
    for n, tag, name in [(5,"phase1_result5","§4 残量-距离界"),(6,"phase1_result6","§5 统一定理"),
                         (7,"phase1_result7","§6 实验方案"),(8,"phase1_result8","§7 形式化映射")]:
        t = (W / "gpt_review" / "phase1" / f"gpt_p1_task{n}.answer.md").read_text(encoding="utf-8")
        ans = re.search(r"```"+tag+r"\n(.*?)\n```", t, re.S).group(1)
        parts.append(f"\n========== {name}（当前定稿 JSON）==========\n{ans}")

    # GPT 改善对账表摘要（表头 + 立场列即可，让全文终审知道分块已改善过）
    recon = (CR / "claude_vs_gpt_reconciliation.md").read_text(encoding="utf-8")
    parts.append("\n========== 上一轮：Claude 分块终审 → GPT 改善对账 ==========")
    parts.append("结论：Claude 分块终审四块均判 MINOR_REVISION，提 25 条意见；GPT 对全部 25 条给出 IMPROVE 文本、0 抗辩。改善补丁已归档。")
    parts.append(recon[:6000])

    # 数值认证
    vlog = (REPO / "phase1_revision" / "low_period_verify_result.log").read_text(encoding="utf-8")
    parts.append("\n========== 低周期数值认证（mpmath 90 位，6/6 PASS）==========\n" + vlog)

    return "\n\n".join(parts)


SYSTEM = (
    "你是一位复动力系统与分析方向的资深教授、学位论文答辩委员会主席，正在对一份研究论文档案做**全文终审**。"
    "这份档案是某研究项目 Phase 0/1 的完整修订成果，涵盖定理审计、残量-距离界、统一定理、计算实验方案与 Lean 形式化映射。"
    "你的标准是该方向研究生毕业论文（硕士/博士）的答辩水准。\n"
    "纪律：以数学事实为准；不编造文献/定理/编译结果；严格区分已证、条件性、数值证据、开放问题；"
    "若全文达到可答辩水准且无实质问题，明确给出 PASS，不为显得严格而制造问题；不修改任何文件。"
)


def main():
    outf = OUT / "fulltext_review.md"
    if outf.exists() and extract_json(outf.read_text(encoding="utf-8")):
        print("[skip] fulltext review exists"); return
    full = build_fulltext()
    print(f"fulltext chars: {len(full)}", flush=True)
    prompt = (
        "# 全文终审任务（答辩委员会主席视角）\n\n" + SYSTEM + "\n\n"
        "## 全文终审维度\n"
        "1. **全局数学一致性**：各节符号、定义、结论是否自洽；跨节引用是否准确；有无相互矛盾。\n"
        "2. **论文完整性与结构**：作为一份完整论文/论文档案，综述、章节、诚实边界是否完整、层次清晰、可独立阅读。\n"
        "3. **诚信边界总审**：全文是否在任何一处把条件性说成无条件、数值证据说成已证、预计说成实测、方案说成实测数据。\n"
        "4. **已达水准判断**：综合判断全文是否达到可答辩水准，以及尚存的必须修改项。\n\n"
        "## 严格输出格式\n"
        "最后输出一个 ```fulltext_review ... ``` fenced block，内含 JSON：\n"
        '{"verdict":"PASS|MINOR_REVISION|MAJOR_REVISION|REJECT","global_issues":["位置:问题:修正",...],'
        '"integrity_issues":[...],"structure_issues":[...],"must_fix":[...],'
        '"public_repo_ready":true或false,"summary":"作为答辩委员会主席的总体评语与结论"}\n'
        "用中文。若无实质问题请 PASS 并置 public_repo_ready=true；improvements 类非必须建议写入 global_issues 但 verdict 仍可 PASS。\n\n"
        "## 全文材料\n" + full
    )
    for k in range(1, 3):
        t0 = time.time()
        try:
            r = chat([{"role": "user", "content": prompt}], effort="xhigh", max_tokens=None, log=True)
            dt = round(time.time()-t0,1)
            tok = int((r.usage or {}).get("completion_tokens") or 0)
            obj = extract_json(r.text)
            (OUT / "fulltext_review.raw.md").write_text(r.text, encoding="utf-8")
            ok = bool(obj and obj.get("verdict"))
            print(f"try{k} {dt}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={ok}", flush=True)
            if ok:
                outf.write_text(r.text, encoding="utf-8")
                print("VERDICT:", obj["verdict"], "public_repo_ready:", obj.get("public_repo_ready"), flush=True)
                return
            else:
                print("  no verdict block, head:", repr(r.text[:300]), flush=True)
        except Exception as e:
            print(f"try{k} EXC {type(e).__name__}: {e}", flush=True)


if __name__ == "__main__":
    main()
