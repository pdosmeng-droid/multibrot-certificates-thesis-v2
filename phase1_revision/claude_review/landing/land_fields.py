#!/usr/bin/env python3
"""逐字段统稿落地：把已审定补丁整合进 §4–§7 answer.md 的 JSON 字段。
用法: python3 land_fields.py task8 axiom_policy imp_8_e1 imp_8_f0 ft_g1
      python3 land_fields.py --all        # 全量（用 FIELDS 映射）
单字段单请求、xhigh、max_tokens=None、失败重试、结果落 landing/out/。
runner 只做整合与写回，不裁决数学（补丁已审定）。
"""
import os, sys, re, json, time, traceback
from pathlib import Path
W=Path("/workspace")
for line in (W/"oma_secrets"/"env.gpt_new").read_text().splitlines():
    line=line.strip()
    if line and not line.startswith("#") and "=" in line:
        k,v=line.split("=",1); os.environ[k]=v
os.environ["GPT_STREAM"]="true"; os.environ["GPT_TIMEOUT_SEC"]="900"
# 2026-12-05: [官key]gpt-6.2-astra 渠道临时 503(model_unavailable)，切到同模型无前缀渠道，thinking 档不变
os.environ["GPT_MODEL"]="gpt-6.2-astra"
sys.path.insert(0,"/workspace/goldbach-solver")
from solver.llm import chat

G=W/"gpt_review"/"phase1"
CR=W/"claude_review"
OUT=W/"landing"/"out"; OUT.mkdir(parents=True,exist_ok=True)
NOTATION=(W/"landing"/"notation.md").read_text(encoding="utf-8")

# field -> (task_no, [patch_ids])  覆盖 39 条待并入 + 已并入的同字段一并统稿
FIELDS={
 # §4 task5
 "relaxation_sources":(5,["imp_5_f0","imp_5_f1","ft_g1","ft_m3","ft_s1"]),
 "lower_bound":(5,[]),
 "weighted_estimate":(5,["imp_5_e0","imp_5_f3","ft_m1"]),
 "exact_period_split":(5,["imp_5_f0","imp_5_f1"]),
 "smaller_exponent":(5,[]),
 "local_bounds":(5,["imp_5_f0","imp_5_f1","ft_g2","ft_g3","ft_m5","ft_m6","ft_s1"]),
 "low_period_check":(5,["imp_5_f2","ft_i2","ft_s1"]),
 "boundary":(5,["imp_5_f2","ft_i2","ft_m3","ft_s1"]),
 # §5 task6
 "existence":(6,["imp_6_f0","imp_6_f4","imp_6_f5"]),
 "uniqueness":(6,["imp_6_f1"]),
 "identity":(6,["imp_6_e0","imp_6_e1","imp_6_f2","ft_g1"]),
 "error_bound":(6,["imp_6_e2","ft_g1"]),
 "decision_semantics":(6,["imp_6_f3","ft_g1"]),
 "correctness_termination":(6,["imp_6_f3","imp_6_f4","ft_m1"]),
 "end_to_end_example":(6,["imp_6_f4","imp_6_f5","ft_g1"]),
 # §6 task7
 "q3_design":(7,["imp_7_f0","imp_7_f1"]),
 "ground_truth":(7,["imp_7_f0","imp_7_f1"]),
 "extension_plan":(7,["imp_7_f0","imp_7_f1"]),
 "strict_decision":(7,["imp_7_f0","imp_7_f1","ft_s2"]),
 "experiment_discipline":(7,["imp_7_f0","imp_7_f1"]),
 "benchmarks":(7,["imp_7_f0","imp_7_f1"]),
 "runner_checklist":(7,["imp_7_f0","imp_7_f1"]),
 # §7 task8
 "formalization_matrix":(8,["imp_8_f1","ft_i1"]),
 "coverage_audit":(8,["imp_8_f2"]),
 "original_first":(8,["imp_8_e0","imp_8_e1","imp_8_f0","imp_8_f3","imp_8_f4","ft_g1"]),
 "axiom_policy":(8,["imp_8_e1","imp_8_f0","ft_g1"]),
}

def load_patches():
    d=(CR/"improvement_dossier.md").read_text(encoding="utf-8")
    pat=re.compile(r'^#### ([a-z0-9_]+)（(IMPROVE|CONTEST)）\s*$',re.M)
    ms=list(pat.finditer(d)); b={}
    for i,m in enumerate(ms):
        end=ms[i+1].start() if i+1<len(ms) else len(d)
        b[m.group(1)]=d[m.start():end]
    return b
PATCHES=load_patches()

def load_answer(n):
    p=G/f"gpt_p1_task{n}.answer.md"
    t=p.read_text(encoding="utf-8")
    m=re.search(r"```phase1_result"+str(n)+r"\n(.*?)\n```",t,re.S)
    return p,json.loads(m.group(1))

def build_prompt(field,n,pids,cur):
    mats="\n\n".join(f"===== 补丁 {pid} =====\n{PATCHES[pid]}" for pid in pids) if pids else "（本字段无专属补丁，仅按全局符号表统一记号、清除生成过程措辞。）"
    return f"""# 任务：统稿落地——产出定稿字段的最终文本（数学作者）

你是论文作者。终审（Claude opus 5.5，复动力方向）提出的所有意见已由你逐条给出 IMPROVE 改善文本并归档。现在请你**执行落地**：把下列补丁的改善文本整合进该字段的当前定稿文本，产出可直接替换进定稿的该字段**完整最终文本**。

## 强制约束
1. **不改变任何数学结论、常数、公式的值、不等式方向、证明逻辑**。补丁只涉及记号统一、定义自含、定理出处、体例、措辞、生成过程措辞清理。
2. **全局符号表（必须遵守，最高优先级）**：
<notation>
{NOTATION}
</notation>
3. 按数学对象（定义）替换记号，不按字形全局替换；同一对象全稿唯一记号。
4. 清除「本轮/题面/题给材料/本次交付/所给任务书引文/待编译」等指向生成过程的措辞，改为对论文自身的陈述（如「本节未运行 SageMath」）。保留所有实质数学内容。
5. 补丁里的「【以…替换…】」「【插入…】」等编辑指令是对你（作者）的指令：据此改写当前文本，最终文本中**不得残留**这些编辑指令或方括号说明。
6. 保留当前文本中未被补丁触及的段落与全部数学细节；不要精简、不要概括、不要省略公式。
7. 不要编造文献出处、编译结果或日志路径；补丁中已有的出处照抄，没有的不新增。

## 本字段：{field}（定稿 §{n-4}，task{n}）
### 当前定稿文本
<current>
{cur}
</current>

### 相关已审定补丁（改善文本）
{mats}

## 输出格式
只输出一个 ```landed ... ``` fenced block，内含该字段**完整最终文本**（纯文本 + LaTeX，$...$ 行内公式，块公式用 \[...\]）。从字段第一句到最后一句完整给出，不要省略号，不要解释，不要编号清单式地说明你改了什么。务必收尾。"""

def call(field,n,pids,cur):
    rp=OUT/f"{field}.json"
    if rp.exists():
        try:
            o=json.loads(rp.read_text(encoding="utf-8"))
            if o.get("ok"): print(f"[skip {field}]",flush=True); return True
        except Exception: pass
    prompt=build_prompt(field,n,pids,cur)
    for k in range(1,3):
        t0=time.time()
        try:
            r=chat([{"role":"user","content":prompt}],effort="xhigh",max_tokens=None,log=True)
            mm=re.search(r"```landed\n(.*?)\n```",r.text,re.S)
            tok=int((r.usage or {}).get("completion_tokens") or 0)
            parsed=bool(mm and len(mm.group(1))>200)
            print(f"[{field}] try{k} {round(time.time()-t0,1)}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={parsed}",flush=True)
            if parsed:
                obj={"ok":True,"field":field,"task":n,"patches":pids,"text":mm.group(1).strip()}
                rp.write_text(json.dumps(obj,ensure_ascii=False,indent=2),encoding="utf-8")
                print(f"  landed chars={len(obj['text'])} (was {len(cur)})",flush=True)
                return True
            (OUT/f"{field}.raw.md").write_text(r.text,encoding="utf-8")
        except Exception as e:
            print(f"[{field}] try{k} EXC {type(e).__name__}: {e}",flush=True)
    return False

def main():
    args=sys.argv[1:]
    if args and args[0]=="--all":
        todo=[(f,)+FIELDS[f] for f in FIELDS]
    elif len(args)>=2:
        task=int(args[0]); field=args[1]; pids=args[2:]
        todo=[(field,task,pids)]
    else:
        print("usage: land_fields.py FIELD TASK PATCH... | --all"); return
    res={}
    for field,n,pids in todo:
        _,d=load_answer(n)
        if field not in d:
            print(f"[warn] {field} not in task{n}",flush=True); res[field]=False; continue
        res[field]=call(field,n,pids,d[field])
    print("\nSUMMARY:",json.dumps(res,ensure_ascii=False),flush=True)

if __name__=="__main__": main()
