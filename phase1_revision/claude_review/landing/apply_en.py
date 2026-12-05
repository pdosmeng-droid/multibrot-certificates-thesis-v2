#!/usr/bin/env python3
"""把英文落地块写入 README.en.md。"""
import re,json,shutil
from pathlib import Path
W=Path("/workspace"); OUT=W/"landing"/"out"
R=W/"artifacts_repo"/"mandelbrot"; en=R/"README.en.md"
md=en.read_text(encoding="utf-8"); shutil.copy(en,str(en)+".pre_landing.bak")
def body(k):
    p=OUT/f"{k}.json"
    return json.loads(p.read_text(encoding="utf-8"))["body"] if p.exists() else None
errs=[]
# 1. results + refs 插到首个 --- 后
rt,rf=body("en_results"),body("en_refs")
if rt and rf:
    idx=md.find("\n---\n")
    if idx<0: errs.append("英文 README 找不到首个 ---")
    else:
        md=md[:idx]+"\n\n"+rt+"\n\n"+rf+"\n"+md[idx:]
        print("en: 插入 Results at a Glance + References",flush=True)
else: errs.append("en_results/en_refs 未就绪")
# 2. file index 替换 III 节
fi=body("en_index")
if fi:
    m=re.search(r"## III\. Repository Directory Structure.*?(?=\n---\n)",md,re.S)
    if not m: errs.append("英文 README 找不到 III 节")
    else:
        md=md[:m.start()]+fi+"\n"+md[m.end():]
        print("en: 替换 File Index",flush=True)
else: errs.append("en_index 未就绪")
# 3. status fix
sf=body("en_status")
if sf:
    items=sf.get("patches",[]) if isinstance(sf,dict) else []
    for i,it in enumerate(items):
        anc=it.get("anchor_text",""); rep=it.get("replacement","")
        if not anc or anc not in md:
            errs.append(f"en status[{i}] 锚点未找到「{anc[:50]}」"); continue
        md=md.replace(anc,rep,1); print(f"en: status[{i}] 替换",flush=True)
else: errs.append("en_status 未就绪")
en.write_text(md,encoding="utf-8")
print("README.en.md 写回完成",flush=True)
if errs:
    print("=== 问题 ===",flush=True)
    for e in errs: print(" ERR",e,flush=True)
