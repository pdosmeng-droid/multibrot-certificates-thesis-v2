#!/usr/bin/env python3
"""生成终审闭环对账报告：Claude 问题 -> 分流 -> GPT/Gemini 响应 -> Claude 裁决 -> 落地状态。"""
import json
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"


def load(p):
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else None


def main():
    issues_doc = load(FB / "issues_all.json")
    if not issues_doc:
        print("issues_all.json 未就绪"); return
    issues = issues_doc["issues"]
    summary = issues_doc["summary"]

    gpt_resp = {r["id"]: r for r in (load(FB / "gpt_math" / "responses.json") or [])}
    gem_resp = {r["id"]: r for r in (load(FB / "gemini_repo" / "responses.json") or [])}
    rulings = {r["id"]: r for r in (load(FB / "contest_claude" / "rulings.json") or [])}
    landed = load(FB / "resolutions" / "landed.json") or {}

    lines = [
        "# 全仓库终审定稿 · 闭环对账报告",
        "",
        "## 一、终审概况",
        "",
        f"- **终审者**：Claude opus 5.5（xhigh），以复动力方向专家 + 研究生毕业论文答辩标准，对整个 public 仓库分 5 块终审。",
        f"- **分块结论**：" + "；".join(f"{k}={v}" for k, v in summary["verdicts"].items()),
        f"- **问题总数**：{summary['total']} 条（MATH {summary['math_count']} 条 → GPT；REPO {summary['repo_count']} 条 → Gemini）。",
        f"- **严重度**：CRITICAL {summary['severity_breakdown']['CRITICAL']} / MAJOR {summary['severity_breakdown']['MAJOR']} / MINOR {summary['severity_breakdown']['MINOR']}。",
        "",
        "## 二、处置原则",
        "",
        "- 每条终审问题标注 `category`：MATH（论文/Lean/声明数学）交论文作者 GPT 修改或抗辩；REPO（仓库组织/描述/链接/PDF/一致性）交仓库维护者 Gemini 修改或抗辩。",
        "- 作者/维护者可接受（MATH=IMPROVE / REPO=ACCEPT）并给出修正文本，或抗辩（CONTEST）并给理由。",
        "- 所有 CONTEST 交回终审者 Claude 复核：`upheld`=抗辩成立撤销问题，`overruled`=抗辩不成立维持问题。",
        "- 总执行（本 runner）只做分流、调用、写回、校验与发布，不裁决任何数学冲突；文书全程留痕。",
        "",
        "## 三、逐条闭环",
        "",
        "| id | 类别 | 严重度 | 定位 | Claude 问题 | 响应方 | 决定 | 抗辩裁决 | 落地 |",
        "|---|---|---|---|---|---|---|---|---|",
    ]
    for it in issues:
        iid = it["id"]
        resp = gpt_resp.get(iid) if it["category"] == "MATH" else gem_resp.get(iid)
        who = "GPT" if it["category"] == "MATH" else "Gemini"
        decision = resp.get("decision", "待处理") if resp else "待处理"
        ruling = rulings.get(iid, {}).get("ruling", "") if decision == "CONTEST" else ""
        if decision == "CONTEST" and ruling:
            decision_show = f"CONTEST→{ruling}"
        else:
            decision_show = decision
        land = "已落地" if landed.get(iid) else ("—" if decision in ("IMPROVE", "ACCEPT") and not resp else "待落地")
        prob = it["problem"].replace("|", "\\|").replace("\n", " ")[:70]
        lines.append(
            f"| {iid} | {it['category']} | {it['severity']} | {it['location'][:30].replace('|','/')} | "
            f"{prob} | {who} | {decision_show} | {ruling} | {land} |"
        )

    lines += ["", "## 四、详细逐条记录", ""]
    for it in issues:
        iid = it["id"]
        resp = gpt_resp.get(iid) if it["category"] == "MATH" else gem_resp.get(iid)
        ruling = rulings.get(iid)
        lines += [
            f"### {iid}（{it['category']} / {it['severity']}）",
            "",
            f"- **定位**：{it['location']}",
            f"- **Claude 问题**：{it['problem']}",
            f"- **Claude 建议**：{it['suggestion']}",
        ]
        if resp:
            lines += [
                f"- **响应决定**：{resp.get('decision')}",
                f"- **响应理由**：{resp.get('reason', '')}",
            ]
            if resp.get("text"):
                txt = resp["text"]
                lines += ["- **修正文本/方案**：", "", "```text", txt[:4000], "```", ""]
        if ruling:
            lines += [
                f"- **Claude 抗辩裁决**：{ruling.get('ruling')} — {ruling.get('reason', '')}",
            ]
        lines += [""]

    out = FB / "closure_report.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print("WROTE", out, "lines:", len(lines), flush=True)


if __name__ == "__main__":
    main()
