#!/usr/bin/env python3
"""Claude opus 5.5 (xhigh) 对整个 public 仓库做终审定稿。

分 5 块审稿（论文 §4-§5 / §6-§7 / Phase0 定理审计 / Lean 形式化 / README+仓库一致性），
每块单请求、xhigh、max_tokens=None、流式抗截断、失败重试、断点续跑。

每条问题强制标注 category：
  - MATH : 论文数学、Lean 形式化数学、声明/公理的数学正确性 -> 交回 GPT
  - REPO : 仓库组织、文件索引、README 描述、链接、PDF、中英一致性、状态表述 -> 交 Gemini

runner 只汇编材料、调用、解析、归档，不裁决任何数学冲突。
"""
import os, sys, re, json, time, traceback
from pathlib import Path

W = Path("/workspace")
REPO = W / "artifacts_repo" / "mandelbrot"
OUT = W / "final_audit" / "claude_blocks"
OUT.mkdir(parents=True, exist_ok=True)

# 加载 Claude 配置并映射到 llm.py 读取的 GPT_* 变量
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

SYSTEM = (
    "你是一位复动力系统与分析方向的资深教授，同时熟悉 Lean 4 / Mathlib 形式化与学术仓库工程，"
    "正在以「该方向研究生毕业论文答辩委员会」的严格标准，对整个 public 研究仓库做**终审定稿**。\n"
    "纪律：\n"
    "- 以数学事实为准；不编造文献、定理、编译结果或公理审计结论；严格区分「已证」「条件性」「数值复核」「方案」「开放问题」。\n"
    "- 达到可答辩水准且无实质问题就明确给 PASS，不为显得严格而制造问题；宁缺毋滥。\n"
    "- 你只输出审议意见，不修改任何文件。\n"
    "- 每条问题**必须**标注 category：MATH 或 REPO（定义见下），供后续分流给不同作者处理。\n\n"
    "## category 判定规则（关键）\n"
    "- **MATH**：论文命题/证明/常数/指数的数学错误与论证缺口；Lean 代码的数学或逻辑错误；"
    "声明与论文命题的对应关系错误；公理边界、定理覆盖的数学表述错误；数值结论的真实性。"
    "这些问题将交回论文作者 GPT 修改或抗辩。\n"
    "- **REPO**：仓库组织、文件索引/路径、README 描述与状态表述、中英一致性、失效链接、"
    "PDF 呈现、命名体例、清单遗漏、过时措辞、可复现性说明的工程层面问题（不涉及数学内容对错）。"
    "这些问题将交仓库维护者 Gemini 修改或抗辩。\n"
    "- 若一条问题同时涉及两者，拆成两条分别标注。"
)


def extract_json(text):
    for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict) and "issues" in o:
                return o
        except Exception:
            pass
    # fallback brace matching on the last fenced block
    s = text.find("{")
    best = None
    while s != -1:
        d = 0
        for i in range(s, len(text)):
            if text[i] == "{": d += 1
            elif text[i] == "}":
                d -= 1
                if d == 0:
                    try:
                        o = json.loads(text[s:i+1])
                        if isinstance(o, dict) and "issues" in o:
                            best = o
                    except Exception:
                        pass
                    break
        s = text.find("{", s + 1)
    return best


def rd(rel):
    p = REPO / rel
    return p.read_text(encoding="utf-8") if p.exists() else f"[缺失文件: {rel}]"


def build_materials():
    blocks = {}
    # A: 论文 §4-§5
    blocks["A_paper_4_5"] = (
        "========== §4 残量—距离界改进（最终定稿）==========\n" + rd("phase1_revision/residue_distance_improvement.md") +
        "\n\n========== §5 统一定理（最终定稿）==========\n" + rd("phase1_revision/unified_certificate.md")
    )
    # B: 论文 §6-§7
    blocks["B_paper_6_7"] = (
        "========== §6 计算实验方案（最终定稿）==========\n" + rd("phase1_revision/experiment_report.md") +
        "\n\n========== §7 Lean 形式化映射（最终定稿）==========\n" + rd("phase1_revision/formalization_matrix.md")
    )
    # C: Phase0 定理审计
    blocks["C_phase0_audit"] = (
        "========== 定理审计报告 proof_audit.md ==========\n" + rd("phase0_revision/proof_audit.md") +
        "\n\n========== 修订计划 Mandelbrot_Research_Revision_Plan.md ==========\n" + rd("phase0_revision/Mandelbrot_Research_Revision_Plan.md") +
        "\n\n========== errata.md ==========\n" + rd("phase0_revision/errata.md")
    )
    # D: Lean 形式化代码 + 声明 + 公理审计
    lean_files = [
        "area_decrease_scratch.lean", "center_chain.lean", "center_jet.lean", "escape_layers.lean",
        "failure_area_product.lean", "multibrot_gemini_porosity.lean", "multibrot_r1_h1.lean",
        "multibrot_r1_h2_limb_tube.lean", "multibrot_r1_h2_reduction.lean", "multibrot_r1_neutral_window.lean",
        "orbit_tube.lean", "return_box.lean", "short_return_cover.lean", "tower_weight.lean", "weight_check.lean",
    ]
    dparts = ["========== Lean 形式化源码（15 个文件）=========="]
    for f in lean_files:
        dparts.append(f"\n----- {f} -----\n" + rd(f))
    dparts.append("\n========== 公理审计 axiom_audit.txt ==========\n" + rd("phase0_revision/axiom_audit.txt"))
    dparts.append("\n========== Lean 编译日志 lean_build.log ==========\n" + rd("phase0_revision/lean_build.log"))
    for lf in ["h2_limb_tube_compile.log", "h2_neutral_compile.log", "h2_reduction_compile.log", "gemini_porosity_compile.log"]:
        dparts.append(f"\n---------- {lf} ----------\n" + rd(lf))
    blocks["D_lean_formalization"] = "\n".join(dparts)
    # E: README + 仓库一致性
    blocks["E_readme_repo"] = (
        "========== README.md（中文权威入口）==========\n" + rd("README.md") +
        "\n\n========== README.en.md（英文版）==========\n" + rd("README.en.md") +
        "\n\n========== 交付文件清单（phase1_revision 关键文件）==========\n" +
        "\n".join("- phase1_revision/" + x for x in [
            "residue_distance_improvement.md", "unified_certificate.md", "experiment_report.md",
            "formalization_matrix.md", "low_period_verify_mpmath.py", "low_period_verify_result.log",
            "gemini_finalcheck_task5.md", "gemini_finalcheck_task6.md", "gemini_finalcheck_task7.md", "gemini_finalcheck_task8.md",
        ]) +
        "\n\n说明：仓库根目录还含 README.zh.pdf / README.en.pdf（由两版 README 渲染），"
        "phase1_revision/claude_review/ 内有 44 条改善补丁全集 improvement_dossier.md 与 landing/ 统稿产物，"
        "phase1_revision/bicheck/ 内有 GPT↔Gemini 双向复核对账。"
    )
    return blocks

BLOCK_DESC = {
    "A_paper_4_5": "论文 §4（残量—距离界）与 §5（统一定理）：数学正确性、证明缺口、常数/指数依据、诚实边界。",
    "B_paper_6_7": "论文 §6（计算实验方案）与 §7（Lean 形式化映射）：数学正确性、实验方案严谨性、声明与定理的对应关系、公理边界。",
    "C_phase0_audit": "Phase0 定理审计、修订计划、errata：定理 A/B 的审计结论是否自洽，GAP 是否如实标注，是否过度声称。",
    "D_lean_formalization": "Lean 形式化代码与声明：代码数学/逻辑正确性、声明是否名实相符、公理审计与编译记录表述、与论文命题的对应关系。"
                            "注意区分：Lean 代码的数学错误/声明对应错误=MATH；文件命名/组织/体例=REPO。",
    "E_readme_repo": "README 中英两版与仓库一致性：描述与状态表述准确性、中英一致、链接/路径有效性、文件索引完整性、"
                     "PDF 与清单、过时措辞。注意区分：README 中数学结论的错误=MATH；描述/状态/链接/索引/一致性/体例=REPO。",
}

def build_prompt(bkey, materials):
    return (
        f"# 全仓库终审任务 · 分块 {bkey}\n\n"
        f"{SYSTEM}\n\n"
        "## 本块审稿范围\n" + BLOCK_DESC[bkey] + "\n\n"
        "## 审议维度（逐项给结论）\n"
        "1. **数学正确性/逻辑严谨**：定义、命题、证明、常数指数、代码逻辑是否成立，有无缺口或错误。\n"
        "2. **毕业论文水准**：作为该方向研究生论文的一节，是否达到可答辩严谨度。\n"
        "3. **诚信边界**：是否把条件性说成无条件、数值证据说成已证、方案说成实测、编译/公理审计有据还是无据。\n"
        "4. **仓库工程**（适用时）：组织、索引、链接、中英一致、状态表述、可复现性。\n\n"
        "## 严格输出格式\n"
        f"最后输出一个 ```claude_audit_{bkey} ... ``` fenced block，内含 JSON：\n"
        '{"verdict":"PASS|MINOR_REVISION|MAJOR_REVISION|REJECT",'
        '"issues":[{"id":"<块前缀+序号,如 A1>","category":"MATH|REPO","severity":"CRITICAL|MAJOR|MINOR",'
        '"location":"<文件:字段/行/声明名>","problem":"<具体问题>","suggestion":"<修正建议或抗辩要点>"}],'
        '"summary":"<作为答辩委员的总体评语>"}\n'
        "用中文。无实质问题就 verdict=PASS 且 issues=[]（非必须建议可放 summary）。"
        "每条问题必须有唯一 id 与合法 category。请基于以下**最终定稿材料**审议。\n\n"
        "## 待审材料\n" + materials
    )


def call(bkey, materials):
    rp = OUT / f"{bkey}.json"
    if rp.exists():
        try:
            o = json.loads(rp.read_text(encoding="utf-8"))
            if "verdict" in o:
                print(f"[skip {bkey}] exists", flush=True)
                return True
        except Exception:
            pass
    prompt = build_prompt(bkey, materials)
    for k in range(1, 3):
        t0 = time.time()
        try:
            r = chat([{"role": "user", "content": prompt}], effort="xhigh", max_tokens=None, log=True)
            dt = round(time.time() - t0, 1)
            tok = int((r.usage or {}).get("completion_tokens") or 0)
            obj = extract_json(r.text)
            (OUT / f"{bkey}.raw.md").write_text(r.text, encoding="utf-8")
            ok = bool(obj and obj.get("verdict"))
            n_issues = len(obj.get("issues", [])) if obj else 0
            cat = {}
            for it in (obj or {}).get("issues", []):
                cat[it.get("category", "?")] = cat.get(it.get("category", "?"), 0) + 1
            print(f"[{bkey}] try{k} {dt}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={ok} "
                  f"verdict={obj.get('verdict') if obj else '?'} issues={n_issues} cat={cat}", flush=True)
            if ok:
                rp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
                return True
            else:
                print(f"    !! head={r.text[:200]!r}", flush=True)
        except Exception as e:
            print(f"[{bkey}] try{k} EXC {type(e).__name__}: {e}", flush=True)
    return False


if __name__ == "__main__":
    mats = build_materials()
    only = sys.argv[1:] or list(mats)
    res = {}
    for bkey in only:
        if bkey not in mats:
            print(f"[warn] unknown block {bkey}", flush=True)
            continue
        try:
            res[bkey] = call(bkey, mats[bkey])
        except Exception:
            traceback.print_exc()
            res[bkey] = False
    print("\nSUMMARY:", json.dumps(res, ensure_ascii=False), flush=True)
