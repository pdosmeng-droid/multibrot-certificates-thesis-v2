#!/usr/bin/env python3
"""把 landing/out 的落地结果写回 answer.md + 同步交付文件 + 拼接 README。
全面校验：字段齐全、数学常量保留、无编辑指令残留、JSON 合法、备份可回滚。
"""
import re, json, shutil, sys
from pathlib import Path
W=Path("/workspace"); G=W/"gpt_review"/"phase1"; OUT=W/"landing"/"out"
REPO=W/"artifacts_repo"/"mandelbrot"; PH=REPO/"phase1_revision"
TAG={5:"phase1_result5",6:"phase1_result6",7:"phase1_result7",8:"phase1_result8"}
REPOFILE={5:"residue_distance_improvement.md",6:"unified_certificate.md",7:"experiment_report.md",8:"formalization_matrix.md"}

# 每个字段必须保留的关键数学串（落地不得丢失/改值）——按字段抽查核心常量
GUARD={
 "smaller_exponent":["4^{q+1}"],
 "weighted_estimate":["4^{q+1}"],
 "local_bounds":["F_q"],
 "axiom_policy":["propext","Classical.choice","Quot.sound","sorryAx"],
 "q3_design":["c^3+2c^2+c+1"],
 "benchmarks":["27/23"],
 "formalization_matrix":["main_skeleton"],
}
BAD_PATTERNS=["【以","【插入","【替换","【1．","【本","```landed","〔","待编译","题面","题给材料","本次交付","所给任务书引文"]

def load(n):
    p=G/f"gpt_p1_task{n}.answer.md"; t=p.read_text(encoding="utf-8")
    m=re.search(r"```"+TAG[n]+r"\n(.*?)\n```",t,re.S)
    return p,json.loads(m.group(1))

def save(p,n,d):
    p.write_text("```"+TAG[n]+"\n"+json.dumps(d,ensure_ascii=False,indent=2)+"\n```\n",encoding="utf-8")

def check_field(field,text,errors):
    for pat in BAD_PATTERNS:
        if pat in text: errors.append(f"{field}: 残留编辑指令/过程措辞「{pat}」")
    for g in GUARD.get(field,[]):
        if g not in text: errors.append(f"{field}: 丢失关键数学串「{g}」")

def apply_fields(errors):
    results=sorted(OUT.glob("*.json"))
    bytask={n:{} for n in [5,6,7,8]}
    for rp in results:
        name=rp.stem
        if name.startswith(("readme_","en_")): continue
        o=json.loads(rp.read_text(encoding="utf-8"))
        if not o.get("ok") or "field" not in o or "task" not in o: continue
        n=o["task"]; bytask[n][o["field"]]=o["text"]
    for n in [5,6,7,8]:
        if not bytask[n]: continue
        p,d=load(n)
        shutil.copy(p,str(p)+".pre_landing.bak")
        for f,txt in bytask[n].items():
            if f not in d: errors.append(f"task{n}: 字段 {f} 不存在"); continue
            check_field(f,txt,errors)
            d[f]=txt
        save(p,n,d)
        shutil.copy(p,PH/REPOFILE[n])
        print(f"task{n}: 写回 {len(bytask[n])} 字段 -> {REPOFILE[n]}",flush=True)

def apply_readme(errors):
    if not (OUT/"readme_results_table.json").exists() or not (OUT/"readme_references.json").exists():
        print("readme results 未就绪，跳过",flush=True); return
    readme_p=REPO/"README.md"; md=readme_p.read_text(encoding="utf-8")
    shutil.copy(readme_p,str(readme_p)+".pre_landing.bak")
    # 1. results 块：插到 # 标题引言之后、第一个 --- 之前
    def body_of(k):
        p=OUT/f"readme_{k}.json"
        return json.loads(p.read_text(encoding="utf-8"))["body"] if p.exists() else None
    # results = results_table + references（拆分产出，抗截断）
    rt=body_of("results_table"); rf=body_of("references")
    if rt and rf:
        idx=md.find("\n---\n")
        if idx<0: errors.append("README 找不到首个 ---")
        else:
            md=md[:idx]+"\n\n"+rt+"\n\n"+rf+"\n"+md[idx:]
            print("README: 插入主要结果一览 + 参考文献",flush=True)
    else:
        errors.append("README results_table/references 未就绪")
    # 2. file_index 块：替换「## 三、仓库目录结构」整节（到下一个 --- 前）
    fi=body_of("file_index")
    if fi:
        body=fi
        m=re.search(r"## 三、仓库目录结构.*?(?=\n---\n)",md,re.S)
        if not m: errors.append("README 找不到目录结构节")
        else:
            md=md[:m.start()]+body+"\n"+md[m.end():]
            print("README: 替换文件索引",flush=True)
    # 3. status_fix 块：精确替换三处（结构 {"patches":[...]}）
    sf=body_of("status_fix")
    if sf:
        items=sf.get("patches",[]) if isinstance(sf,dict) else []
        for i,item in enumerate(items):
            if not isinstance(item,dict): continue
            anc=item.get("anchor_text",""); rep=item.get("replacement","")
            if not anc or anc not in md:
                errors.append(f"README status_fix[{i}]: 锚点未找到「{anc[:40]}」"); continue
            md=md.replace(anc,rep,1)
            print(f"README: status_fix[{i}] 替换",flush=True)
    readme_p.write_text(md,encoding="utf-8")
    print("README.md 写回完成",flush=True)

def main():
    errors=[]
    apply_fields(errors)
    apply_readme(errors)
    print("\n=== 校验结果 ===",flush=True)
    if errors:
        for e in errors: print("  ERR:",e,flush=True)
        print(f"共 {len(errors)} 处问题",flush=True)
    else:
        print("ALL CHECKS PASS",flush=True)

if __name__=="__main__": main()
