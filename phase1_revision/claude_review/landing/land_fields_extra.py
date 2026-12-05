#!/usr/bin/env python3
"""补落 boundary/artifacts/next_steps 字段（按 task 前缀区分同名 key）。"""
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
G=W/"gpt_review"/"phase1"; OUT=W/"landing"/"out"
NOTATION=(W/"landing"/"notation.md").read_text(encoding="utf-8")

# key -> (task, field, patches)
EXTRA={
 "t5_boundary":(5,"boundary",["imp_5_f2","ft_i2","ft_m3","ft_s1"]),
 "t6_boundary":(6,"boundary",["imp_6_f5","ft_m3","ft_s1"]),
 "t7_boundary":(7,"boundary",["imp_7_f0","imp_7_f1","ft_m3","ft_s1"]),
 "t8_boundary":(8,"boundary",["imp_8_f3","ft_m3","ft_s1"]),
 "t5_artifacts":(5,"artifacts",["ft_s1","ft_m3"]),
 "t6_artifacts":(6,"artifacts",["ft_s1","ft_m3"]),
 "t7_artifacts":(7,"artifacts",["ft_s1","ft_m3"]),
 "t8_artifacts":(8,"artifacts",["imp_8_f3","ft_s1","ft_m3"]),
 "t5_next_steps":(5,"next_steps",["ft_m3"]),
 "t6_next_steps":(6,"next_steps",["ft_m3"]),
 "t7_next_steps":(7,"next_steps",["ft_m3","ft_s1"]),
 "t8_next_steps":(8,"next_steps",["imp_8_f3","ft_m3"]),
}
# 用与主脚本相同的补丁解析
d=(W/"claude_review"/"improvement_dossier.md").read_text(encoding="utf-8")
pat=re.compile(r'^#### ([a-z0-9_]+)（(IMPROVE|CONTEST)）\s*$',re.M)
ms=list(pat.finditer(d)); PATCHES={}
for i,m in enumerate(ms):
    end=ms[i+1].start() if i+1<len(ms) else len(d)
    PATCHES[m.group(1)]=d[m.start():end]
def load(n):
    t=(G/f"gpt_p1_task{n}.answer.md").read_text(encoding="utf-8")
    return json.loads(re.search(r"```phase1_result"+str(n)+r"\n(.*?)\n```",t,re.S).group(1))
def prompt(key,n,f,pids,cur):
    mats="\n\n".join(f"===== 补丁 {i} =====\n{PATCHES[i]}" for i in pids)
    extra=""
    if f=="artifacts":
        extra="\n特别要求：artifacts 字段统一改为纯指针句——「artifacts：见 README『随文文件索引』中本节对应条目。」不再逐项列文件名或归档状态；README 索引是唯一清单。"
    if f=="next_steps":
        extra="\n特别要求：删去只交代写作顺序的措辞（上一轮/本轮/按反馈修正）；保留可执行的后续步骤，依赖项改为对定稿命题或公式的引用。"
    return f"""# 任务：统稿落地——产出定稿字段最终文本（数学作者）
你是论文作者。把已审定补丁整合进该字段当前文本，产出可直接替换进定稿的**完整最终文本**。
强制：不改变任何数学结论/常数/公式/状态；按全局符号表统一记号（按定义替换，不按字形）；清除「本轮/题面/题给材料/本次交付/所给任务书引文/待编译/未落盘」等过程措辞，改为对论文自身陈述；补丁里【以…替换…】【插入…】是对你的编辑指令，最终文本不得残留方括号说明或编辑指令；保留未被补丁触及的全部内容，不精简不概括；不编造路径/编译结果。
全局符号表（摘要）：F_q(c)=f_c^{{∘q}}(0)，Q_q 精确周期因子，Q_3=c³+2c²+c+1，输入误差 e，目标精度 ρ，隔离盘 I=D̄(z_I,r_I)。完整约定见：\n{NOTATION[:2500]}
{extra}
## 字段 {f}（task{n}）当前文本
<current>\n{cur}\n</current>
## 相关已审定补丁
{mats}
输出：只输出一个 ```landed ... ``` fenced block，内含该字段完整最终文本。务必收尾。"""
def call(key):
    rp=OUT/f"{key}.json"
    if rp.exists():
        try:
            if json.loads(rp.read_text(encoding="utf-8")).get("ok"): print(f"[skip {key}]",flush=True); return True
        except: pass
    n,f,pids=EXTRA[key]; cur=load(n)[f]
    for k in range(1,3):
        t0=time.time()
        r=chat([{"role":"user","content":prompt(key,n,f,pids,cur)}],effort="xhigh",max_tokens=None,log=True)
        mm=re.search(r"```landed\n(.*?)\n```",r.text,re.S)
        tok=int((r.usage or {}).get("completion_tokens") or 0)
        ok=bool(mm and len(mm.group(1))>20)
        print(f"[{key}] try{k} {round(time.time()-t0,1)}s tok={tok} parsed={ok} chars={len(mm.group(1)) if mm else 0}",flush=True)
        if ok:
            rp.write_text(json.dumps({"ok":True,"field":f,"task":n,"patches":pids,"text":mm.group(1).strip()},ensure_ascii=False,indent=2),encoding="utf-8")
            return True
    return False
if __name__=="__main__":
    keys=sys.argv[1:] or list(EXTRA)
    res={k:call(k) for k in keys}
    print("SUMMARY:",json.dumps(res,ensure_ascii=False),flush=True)
