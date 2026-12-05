#!/usr/bin/env python3
"""L1 统稿符号约定：让 GPT 作者裁决四套互相冲突的记号方案，产出一套 §4–§7 统一符号表。"""
import os, sys, re, time, json
from pathlib import Path
W = Path("/workspace")
for line in (W/"oma_secrets"/"env.gpt_new").read_text().splitlines():
    line=line.strip()
    if line and not line.startswith("#") and "=" in line:
        k,v=line.split("=",1); os.environ[k]=v
os.environ["GPT_STREAM"]="true"; os.environ["GPT_TIMEOUT_SEC"]="900"
sys.path.insert(0,"/workspace/goldbach-solver")
from solver.llm import chat

dossier=(W/"claude_review"/"improvement_dossier.md").read_text(encoding="utf-8")
pat=re.compile(r'^#### ([a-z0-9_]+)（(IMPROVE|CONTEST)）\s*$',re.M)
ms=list(pat.finditer(dossier))
blocks={}
for i,m in enumerate(ms):
    end=ms[i+1].start() if i+1<len(ms) else len(dossier)
    blocks[m.group(1)]=dossier[m.start():end]

IDS=["imp_6_f1","imp_7_f0","ft_g2","ft_m5"]  # 四套互相冲突的符号方案
materials="\n\n".join(f"===== 方案来源 {i} =====\n{blocks[i]}" for i in IDS)

prompt=f"""# 任务：以数学作者身份裁决并产出一套全局统一的符号约定（统稿）

背景：一份复动力系统论文定稿 §4–§7 是按 JSON 字段分次生成的，导致同一个数学对象有多个名字、同一个字母有多种含义。终审提出了四套互相冲突的统一方案。你的任务是从中裁决出**一套**自洽、唯一、可执行的符号约定，供后续逐字段统稿使用。

纪律：
- 你只裁决记号，不新增或改变任何数学结论、常数、公式的值。
- 记号绑定的是数学对象（按定义），不是字形；同一对象在全稿只能有一个名字。
- 对四套方案中没有交集的地方，选一套最清楚、最不易混淆的，并说明理由。
- 不编造文献或编译结果。

## 四套冲突方案（原文）
{materials}

## 输出格式
只输出一个 ```notation ... ``` fenced block，内含 Markdown 表格与规则，结构如下：
1. 「统一符号表」：列｜统一记号｜含义（覆盖 §4–§7 涉及的 F_n/Q_q、p/k/q=pk、三次式、乘子消元式、输入误差 e、目标精度 ρ、隔离盘、端点、差商、d₂ 等）。
2. 「按定义替换规则」：逐条说明旧记号→新记号，并强调按数学对象而非字面替换。
3. 「四方案取舍说明」：简述采纳/舍弃了哪套的哪些部分及理由。
控制输出在 3500 tokens 内，务必收尾。"""

OUT=W/"landing"/"notation.md"
for k in range(1,4):
    t0=time.time()
    r=chat([{"role":"user","content":prompt}],effort="xhigh",max_tokens=None,log=True)
    mm=re.search(r"```notation\n(.*?)\n```",r.text,re.S)
    tok=int((r.usage or {}).get("completion_tokens") or 0)
    print(f"try{k} {round(time.time()-t0,1)}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={bool(mm)}",flush=True)
    if mm:
        OUT.write_text(mm.group(1),encoding="utf-8")
        print("WROTE",OUT,flush=True); break
    (W/"landing"/"notation.raw.md").write_text(r.text,encoding="utf-8")
else:
    print("FAILED all tries",flush=True)
