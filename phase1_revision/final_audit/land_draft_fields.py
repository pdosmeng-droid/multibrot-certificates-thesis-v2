#!/usr/bin/env python3
"""定稿字段统稿落地：把定稿字段类修正交回作者，基于当前字段全文产出完整字段最终文本。

复用上一轮 land_fields.py 的成功模式：单字段单请求、xhigh、max_tokens=None、抗截断。
同字段多问题合并处理。runner 按字段名写回，不裁决数学。

用法: python3 land_draft_fields.py [all|FIELD]
"""
import os, sys, re, json, time
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"
G = W / "gpt_review" / "phase1"
REPO = W / "artifacts_repo" / "mandelbrot"
OUT = FB / "resolutions" / "draft_fields"
OUT.mkdir(parents=True, exist_ok=True)

for line in (W / "oma_secrets" / "env.gpt_new").read_text().splitlines():
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        os.environ[k] = v
os.environ["GPT_MODEL"] = "gpt-6.2-astra"
os.environ["GPT_STREAM"] = "true"
os.environ["GPT_TIMEOUT_SEC"] = "900"
sys.path.insert(0, "/workspace/goldbach-solver")
from solver.llm import chat

TAG = {5: "phase1_result5", 6: "phase1_result6", 7: "phase1_result7", 8: "phase1_result8"}
REPOFILE = {5: "residue_distance_improvement.md", 6: "unified_certificate.md",
            7: "experiment_report.md", 8: "formalization_matrix.md"}

# 字段 -> (task, [问题id])  同字段多问题合并
FIELDS = {
    # §4 task5
    "weighted_estimate": (5, ["A1"]),
    "smaller_exponent": (5, ["A1"]),
    "lower_bound": (5, ["A1"]),
    "low_period_check": (5, ["A1"]),
    "local_bounds": (5, ["A1", "A2"]),
    # §5 task6
    "uniqueness": (6, ["A1"]),
    "identity": (6, ["A2"]),
    "boundary": (6, ["A2", "A4"]),
    "correctness_termination": (6, ["A2"]),
    "end_to_end_example": (6, ["A3"]),
    # §6 task7
    "experiment_discipline": (7, ["B1"]),
    "extension_plan": (7, ["B1"]),
    "strict_decision": (7, ["B5"]),
    # §7 task8
    "axiom_policy": (8, ["B2"]),
    "blockers": (8, ["B2"]),
    "next_steps": (8, ["B6"]),
}

NOTATION = (REPO / "phase1_revision" / "claude_review" / "landing" / "notation.md").read_text(encoding="utf-8")


def load_answer(n):
    t = (G / f"gpt_p1_task{n}.answer.md").read_text(encoding="utf-8")
    return json.loads(re.search(r"```" + TAG[n] + r"\n(.*?)\n```", t, re.S).group(1))


def get_corrections(ids):
    parts = []
    for iid in ids:
        # 原始修正文本（含意图说明）：MATH 在 gpt_math/，REPO 在 gemini_repo/
        src = None
        for sub in ("gpt_math", "gemini_repo"):
            p = FB / sub / f"{iid}.json"
            if p.exists():
                src = p
                break
        if src is None:
            parts.append(f"===== 问题 {iid}（修正文本未找到，请依据问题定位处理） =====")
            continue
        r = json.load(open(src, encoding="utf-8"))
        parts.append(f"===== 问题 {iid} 的修正文本 =====\n{r['text']}")
    return "\n\n".join(parts)


def build_prompt(field, n, ids, cur):
    corr = get_corrections(ids)
    return f"""# 任务：定稿字段统稿落地（数学作者）

你是论文作者。Claude 终审提出的问题已由你给出修正文本。现在执行落地：把下列修正整合进该字段的**当前定稿文本**，产出可直接替换进定稿 JSON 的该字段**完整最终文本**。

## 强制约束
1. 不改变任何数学结论、常数、公式的值、不等式方向；修正只涉及记号统一、定义自含、状态表述、诚信边界。
2. 全局符号表（最高优先级，按定义替换不按字形）：
<notation>
{NOTATION[:6000]}
</notation>
3. 修正文本中对「某字段某部分改成什么」的指令，据此改写当前文本；最终文本不得残留「将…改为…」「替换为…」等编辑指令或方括号说明。
4. 清除「本轮/题面/题给材料/所给任务书引文/待编译」等过程措辞，改为对论文自身的陈述。
5. 保留当前文本中未被修正触及的段落与全部数学细节；不要精简、概括、省略公式。
6. 不编造文献、编译结果、路径。

## 本字段：{field}（task{n}，定稿 §{n-4}）
### 当前定稿文本
<current>
{cur}
</current>

### 相关修正文本（你此前给出）
{corr}

## 输出格式
只输出一个 ```landed ... ``` fenced block，内含该字段**完整最终文本**（从第一句到最后一句，不省略、不解释、不编号说明改了什么）。务必收尾。"""


def call(field, n, ids, cur):
    rp = OUT / f"{field}.json"
    if rp.exists():
        try:
            o = json.loads(rp.read_text(encoding="utf-8"))
            if o.get("ok"):
                print(f"[skip {field}]", flush=True)
                return True
        except Exception:
            pass
    prompt = build_prompt(field, n, ids, cur)
    for k in range(1, 3):
        t0 = time.time()
        try:
            r = chat([{"role": "user", "content": prompt}], effort="xhigh", max_tokens=None, log=True)
            mm = re.search(r"```landed\n(.*?)\n```", r.text, re.S)
            tok = int((r.usage or {}).get("completion_tokens") or 0)
            ok = bool(mm and len(mm.group(1)) > 100)
            print(f"[{field}] try{k} {round(time.time()-t0,1)}s tok={tok} chars={len(r.text)} parsed={ok}", flush=True)
            if ok:
                o = {"ok": True, "field": field, "task": n, "issues": ids,
                     "text": mm.group(1).strip(), "was_len": len(cur)}
                rp.write_text(json.dumps(o, ensure_ascii=False, indent=2), encoding="utf-8")
                print(f"  landed {len(o['text'])} (was {len(cur)})", flush=True)
                return True
            (OUT / f"{field}.raw.md").write_text(r.text, encoding="utf-8")
        except Exception as e:
            print(f"[{field}] try{k} EXC {type(e).__name__}: {e}", flush=True)
    return False


if __name__ == "__main__":
    args = sys.argv[1:]
    keys = [k for k in FIELDS if k in args] if args and args[0] != "all" else list(FIELDS)
    res = {}
    for field in keys:
        n, ids = FIELDS[field]
        d = load_answer(n)
        if field not in d:
            print(f"[warn] {field} not in task{n}", flush=True)
            res[field] = False
            continue
        res[field] = call(field, n, ids, d[field])
    print("\nSUMMARY:", json.dumps(res, ensure_ascii=False), flush=True)
