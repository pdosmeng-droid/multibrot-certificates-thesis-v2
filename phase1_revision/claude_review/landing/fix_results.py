#!/usr/bin/env python3
"""修正 results_table：补真实数据、去HTML标签、去“所给材料”措辞。"""
import os,sys,re,json,time
from pathlib import Path
W=Path("/workspace")
for line in (W/"oma_secrets"/"env.gpt_new").read_text().splitlines():
    line=line.strip()
    if line and not line.startswith("#") and "=" in line:
        k,v=line.split("=",1); os.environ[k]=v
os.environ["GPT_STREAM"]="true"; os.environ["GPT_TIMEOUT_SEC"]="900"
os.environ["GPT_MODEL"]="gpt-6.2-astra"
sys.path.insert(0,"/workspace/goldbach-solver")
from solver.llm import chat
OUT=W/"landing"/"out"

prompt="""# 任务：修订「主要结果一览」为 README 定稿节（数学作者）

下面是一份待修订的 README 草稿节。问题：(1) 含 HTML 标签 <a href>/<code>，必须改为 Markdown 链接 [text](path)；(2) 多处「所给材料未列…」「未载明」「未提供…」是对写作材料的描述，不是对论文的表述，必须改为论文定稿自身可核对的内容；(3) 部分数据给出真实值后可补全。请据此重写为可直接放入 README 的最终节。

真实数据（用于补全，逐字使用）：
- §4 两段严格不等式：q≥3 时 C_q^*<S_q<C_q；q=1,2 第一段取等（值 1、2）。
- §6 q=4,5,6 计数：中心计数 1,1,3,6,15,27，验收值 (3,15)、(4,56)、(7,182)；外射线 tuning 射线角分母对 (22,25)、(38,41)、(10,17)、(46,53)、(28,35)。
- mpmath 复核：日志 phase1_revision/low_period_verify_result.log，6/6 PASS，90 位精度，非 QQbar/AA 严格证书。
- 定理 A/B 位置：其原陈述见 phase0_revision/Mandelbrot_Research_Revision_Plan.md；状态按全文终审：定理 B 独立审计 PASS、定理 A MINOR_GAP（见 phase0_revision/proof_audit.md），故状态列可写「条件性（定理A：端点变体待核）」「已证（定理B：独立审计 PASS）」，证据指向 proof_audit.md。
- 其余「§4 定稿：…」等定位保留，不改写。

强制：不出现任何 <a /<code 等 HTML 标签；不出现「所给材料」「未载明」「未提供」「题面」「本次」等过程措辞；不改数学结论/常数；保留四段（记号/定理A/定理B/状态读法）与结果表结构；保留下方已有正确内容。
输出：只输出一个 ```block ... ``` fenced block，内含修订后的完整中文节。务必收尾。

【待修订草稿】
""" + json.loads((OUT/"readme_results_table.json").read_text(encoding="utf-8"))["body"]

for k in range(1,4):
    t0=time.time()
    r=chat([{"role":"user","content":prompt}],effort="xhigh",max_tokens=None,log=True)
    mm=re.search(r"```block\n(.*?)\n```",r.text,re.S)
    tok=int((r.usage or {}).get("completion_tokens") or 0)
    body=mm.group(1).strip() if mm else ""
    ok=bool(body) and "<a href" not in body and "所给材料" not in body and "未载明" not in body and "未提供" not in body
    print(f"try{k} {round(time.time()-t0,1)}s tok={tok} parsed={bool(mm)} clean={ok} chars={len(body)}",flush=True)
    if ok:
        (OUT/"readme_results_table.json").write_text(json.dumps({"ok":True,"body":body},ensure_ascii=False,indent=2),encoding="utf-8")
        print("WROTE clean results_table",flush=True); break
