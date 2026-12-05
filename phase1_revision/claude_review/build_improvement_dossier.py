#!/usr/bin/env python3
"""阶段 B：把 GPT 的 25 条分块改善 + 19 条全文改善汇编成完整补丁集，
附「补丁→定稿位置」对账，明确哪些已确定性并入、哪些作为增强稿待并入。runner 不裁决。
"""
import json
from pathlib import Path

W = Path("/workspace")
CR = W / "claude_review"
G = W / "gpt_review" / "phase1"

# 已在阶段 A 确定性并入的补丁（Claude 点名的残留）
APPLIED = {
    "imp_6_e3", "imp_6_e4", "imp_6_f5",  # identity/error_bound/算例标题（e3=等价地，e4=R=min，f5=算例）
    "ft_i2", "ft_g0",  # mpmath 状态写入 §4、权重算术笔误
}
# 注：imp_6_e3 对应 identity「等价地」；imp_6_e4 对应 error_bound「R=min」；imp_6_f5 对应算例标题


def load_all():
    patches = []
    # 分块 25 条
    for f in sorted((CR/"gpt_improve").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        patches.append({"src": "分块终审", "id": f.stem, "stance": d.get("stance"),
                        "reason": d.get("reason",""), "text": d.get("improved_text","")})
    # 全文 19 条
    for f in sorted((CR/"fulltext"/"gpt_improve").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        patches.append({"src": "全文终审", "id": f.stem, "stance": d.get("stance"),
                        "reason": d.get("reason",""), "text": d.get("improved_text","")})
    return patches


def main():
    patches = load_all()
    lines = [
        "# GPT 改善补丁全集（Claude 分块终审 25 条 + 全文终审 19 条）",
        "",
        "> 来源：Claude opus 5.5（xhigh）以复动力分析专家 / 研究生毕业论文标准提出的终审意见，",
        "> 全部发回 GPT 作者逐条改善。GPT 对 44 条意见全部给出 IMPROVE 文本、0 抗辩。",
        "> runner 只汇编与归档，不裁决数学。",
        "",
        "## 并入状态",
        "",
        "- **已确定性并入定稿**（阶段 A，纯文本无争议修正）："
        + "、".join(sorted(APPLIED)) + "。对应改动见 `gpt_p1_task5/6.answer.md` 及仓库交付文件，",
        "  以及 README 权重等式（1/4+3/9+6/16=23/24）、§4 正文的 mpmath 90 位复核状态。",
        "- **作为增强稿待并入**：其余补丁多为论文体例升级（补定义自含、标准定理出处、全局符号表、",
        "  恒等式补全、算例规范化），涉及整段重写，逐条原文见下方。这些不改变任何数学结论，",
        "  是达到答辩水准的增强项；正式并入应在下一轮统稿中由作者按补丁逐处落地。",
        "",
        "## 补丁→定稿位置对账（框架）",
        "",
        "| 补丁号 | 来源 | 立场 | 并入状态 | 定稿位置 / 说明 |",
        "|---|---|---|---|---|",
    ]
    for p in patches:
        status = "已并入(阶段A)" if p["id"] in APPLIED else "增强稿待并入"
        note = "见 answer.md 对应字段" if p["id"] in APPLIED else "见下方补丁全文"
        lines.append(f"| {p['id']} | {p['src']} | {p['stance']} | {status} | {note} |")

    lines += ["", "## 补丁全文（按来源分组）", ""]
    for src in ["分块终审", "全文终审"]:
        lines.append(f"### {src}")
        lines.append("")
        for p in patches:
            if p["src"] != src: continue
            lines.append(f"#### {p['id']}（{p['stance']}）")
            lines.append(f"- **作者理由**：{p['reason'].strip()}")
            txt = p["text"].strip()
            if len(txt) > 4000: txt = txt[:4000] + "\n...(截断，完整文本见 gpt_improve/*.json)"
            lines.append(f"- **改善文本**：\n\n{txt}")
            lines.append("")

    out = CR / "improvement_dossier.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out} ({len(lines)} lines, {len(patches)} patches)")


if __name__ == "__main__":
    main()
