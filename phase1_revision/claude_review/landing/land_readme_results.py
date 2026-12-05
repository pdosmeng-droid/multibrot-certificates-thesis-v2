#!/usr/bin/env python3
"""README results 块拆分落地：主要结果一览 / 参考文献 两次请求，缩短输入抗截断。"""
import os, sys, re, json, time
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
OUT=W/"landing"/"out"; OUT.mkdir(exist_ok=True)

SUBS={
 "results_table": """产出「## 主要结果一览」整节（含「记号」「定理 A」「定理 B」「状态读法」四段 + 一张结果表），按补丁 ft_s0 模板，把所有 〔...〕 指令展开为下面素材的实际内容，不得残留方括号：
- C_q^* 与 C_q（定理B 的 2^{(5q-1)/2}）分开定义，不互换不等式；统一记号见素材。
- 定理 A/B 完整陈述用素材原文逐字给出。
- 状态读法：已证/条件性/数值复核/方案/开放。
- 结果表逐行（状态列+证据定位）：§4 C_q^*≤4^{q+1}（已证无条件）、两段严格不等式、加权估计 β_q≤√(3/(q−1))、精确周期分解界与两类下界；§5 三值判据正确性+q=3算例（已证判据）；§6 q=3 全盘 Rouché 身份证书（已证）、q=4/5/6 计数与外射线标签（按依据标注）；mpmath 行（数值复核，日志 phase1_revision/low_period_verify_result.log）。只输出这一节。""",
 "references": """产出「## 参考文献」整节，按补丁 ft_s0 的列表，逐条给出可确定的完整条目：Levin 2002 (Fund. Math. 171)、Levin 2007 (arXiv:math/0702011)、Lau–Schleicher (arXiv:math/9411238)、Douady–Hubbard 二次族外坐标与射线 (Étude dynamique…, Orsay 84-02/85-04)、Douady–Hubbard 直化定理 (On the dynamics of polynomial-like mappings, Ann. Sci. ENS 18 (1985) 287–343)。题名/页码不能从素材确证的保持通用描述，不编造页码。表后用一句话说明正文引用经典结果处须注明所用命题与适用对象。只输出这一节。""",
}

THMAB="- 定理 A：给定精确周期 p 的父中心 a、本原 k 次单位根 ζ 和精确周期 q=pk 的候选中心 r，以有限阶泰勒截断的距离判定卫星身份，不进行路径追踪（原文，phase0_revision/Mandelbrot_Research_Revision_Plan.md）。\n- 定理 B：对所有 q≥1 及 c∈C，dist(c,Z(F_q))≤2^{(5q-1)/2}|F_q(c)|，F_q(c)=f_c^{∘q}(0)，Z(F_q) 为其根集（同源原文）。"
NOT=(W/"landing"/"notation.md").read_text(encoding="utf-8")
# ft_s0 改善文本
d=(W/"claude_review"/"improvement_dossier.md").read_text(encoding="utf-8")
m=re.search(r'^#### ft_s0（IMPROVE）\s*$(.*?)(?=^#### )',d,re.M|re.S)
S0=m.group(0) if m else ""

def build(key):
    return f"""# 任务：README 统稿落地（数学作者，中文）。你是论文作者，把已审定补丁 ft_s0 落地为定稿章节。
强制：不改数学结论/常数/状态；补丁里 〔...〕 是对你的取文指令，须用素材逐字展开，最终文本不得残留 〔〕；不编造题名、页码、日志路径。
统一记号（摘要）：临界轨道 F_q(c)=f_c^{{∘q}}(0)，Q_q 为精确周期因子 F_q=∏_{{d|q}}Q_d；C_q^* 为 §4 最优残量-距离常数，C_q=2^{{(5q−1)/2}} 为定理B显式常数，二者不同；周期三三次式 Q_3=c³+2c²+c+1。
定理原文：{THMAB}

【本块任务】{SUBS[key]}

【补丁 ft_s0 原文（模板）】
{S0}

输出：只输出一个 ```block ... ``` fenced block，内含该节最终中文文本。务必收尾。"""

def call(key):
    rp=OUT/f"readme_{key}.json"
    if rp.exists():
        try:
            if json.loads(rp.read_text(encoding="utf-8")).get("ok"): print(f"[skip {key}]",flush=True); return True
        except Exception: pass
    for k in range(1,4):
        t0=time.time()
        r=chat([{"role":"user","content":build(key)}],effort="xhigh",max_tokens=None,log=True)
        mm=re.search(r"```block\n(.*?)\n```",r.text,re.S)
        tok=int((r.usage or {}).get("completion_tokens") or 0)
        ok=bool(mm and len(mm.group(1))>100)
        print(f"[{key}] try{k} {round(time.time()-t0,1)}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={ok}",flush=True)
        if ok:
            rp.write_text(json.dumps({"ok":True,"body":mm.group(1).strip()},ensure_ascii=False,indent=2),encoding="utf-8")
            return True
    return False

if __name__=="__main__":
    res={k:call(k) for k in SUBS}
    print("SUMMARY:",json.dumps(res,ensure_ascii=False),flush=True)
