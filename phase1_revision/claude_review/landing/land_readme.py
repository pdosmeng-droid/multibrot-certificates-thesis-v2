#!/usr/bin/env python3
"""README 统稿落地：逐块产出待改章节的最终文本，runner 拼接。
每块单请求 xhigh + max_tokens=None。只改数学指明的体例/状态/索引块，不动已正确内容。
"""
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

CR=W/"claude_review"; OUT=W/"landing"/"out"; OUT.mkdir(exist_ok=True)
NOTATION=(W/"landing"/"notation.md").read_text(encoding="utf-8")
README=(W/"artifacts_repo"/"mandelbrot"/"README.md").read_text(encoding="utf-8")
d=(CR/"improvement_dossier.md").read_text(encoding="utf-8")
pat=re.compile(r'^#### ([a-z0-9_]+)（(IMPROVE|CONTEST)）\s*$',re.M)
ms=list(pat.finditer(d)); PATCHES={}
for i,m in enumerate(ms):
    end=ms[i+1].start() if i+1<len(ms) else len(d)
    PATCHES[m.group(1)]=d[m.start():end]

THMAB="""- **定理 A：** 对给定精确周期为 $p$ 的父中心 $a$、本原 $k$ 次单位根 $\\zeta$ 和精确周期为 $q=pk$ 的候选中心 $r$，以有限阶泰勒截断的距离判定卫星身份，不进行路径追踪（来源：`phase0_revision/Mandelbrot_Research_Revision_Plan.md`，原陈述）。
- **定理 B：** 对所有 $q\\ge1$ 及 $c\\in\\mathbb C$，$\\operatorname{dist}(c,Z(F_q))\\le 2^{(5q-1)/2}|F_q(c)|$，其中 $F_q(c)=f_c^{\\circ q}(0)$、$Z(F_q)$ 为其根集（同源原陈述）。"""

BLOCKS={
 "results": {
   "patches":["ft_s0","ft_m5","ft_g2"],
   "anchor":"after_h1",  # 插到 # 标题之后、第一个 --- 之前
   "instr":"""产出「## 主要结果一览」整节（含子节），严格按补丁 ft_s0 的模板，并把其中所有 〔...〕编辑指令展开为定稿实际内容（用下方素材），不得残留方括号指令：
- 记号：用全局符号表；明确区分 $C_q$（定理 B 的显式常数 $2^{(5q-1)/2}$）与 $C_q^*$（§4 的最优残量-距离常数），不把关于一个量的不等式写成另一个量的。
- 定理 A、定理 B 的完整陈述用下方【定理原文素材】，逐字包含全部假设与量词。
- 状态读法按 ft_s0 定义（已证/条件性/数值复核/方案/开放）。
- 结果表按 ft_s0 的表格，逐行填实：§4 的 $C_q^*\\le 4^{q+1}$（已证无条件）、两段严格不等式、加权估计、精确周期分解界与两类下界；§5 判据；§6 q=3 全盘 Rouché 证书、q=4,5,6 计数与外射线标签；mpmath 数值复核行（日志 `phase1_revision/low_period_verify_result.log`）。
- 参考文献按 ft_s0 列出的 Levin 2002/2007、Lau–Schleicher、Douady–Hubbard 两条，题名据素材能确定的写全，不能确定的保持通用描述，不编造页码。"""
 },
 "file_index": {
   "patches":["ft_s1","ft_m3"],
   "anchor":"replace_dir_tree",  # 替换「## 三、仓库目录结构」整节
   "instr":"""产出「## 三、随文文件索引」整节，替换原「仓库目录结构」节。严格按 ft_s1 的模板：表头「所属节｜仓库根目录相对路径｜用途」，表前导语用 ft_s1 原文。逐项列出定稿快照中与 §4–§7 配套的随文文件：按仓库实际文件树（下方素材）填写，实存且对应某节才列入，同一路径只列一次。要点：residue_distance_improvement.md 对应 §4（删除任何「本次未落盘」）；unified_certificate.md 对应 §5；experiment_report.md 与 low_period_verify_* 对应 §6；formalization_matrix.md 对应 §7。不臆造路径。"""
 },
 "status_fix": {
   "patches":["ft_i1","ft_m4","ft_s2"],
   "anchor":"none",
   "instr":"""产出三处「定位锚点 → 替换后文字」的精确修正，供 runner 定位替换：
1. README §五.2 表格中 §7 行：现写「完整的"论文定理—Lean 声明—数学对象—未验证前提"映射表，逐一审计 6 个声明的实际覆盖与公理政策」，这与 §六.5 的「6 个目标声明的映射与待核清单，仅 main_skeleton 的依赖结构已确认」矛盾。给出该单元格的替换文字，与 §六.5 一致（ft_i1）。
2. README §六 增补一段说明 §5 的逻辑地位（ft_m4）：§5 是对 Phase 0 接口 A、B 的条件性组合，非 A、B 的独立证明；给出可插入 §六「条件性结论」条下的文字。
3. README §五.2 表格中 §6 行关于「20 字段记录清单」：按 ft_s2 改为「字段名称及顺序以任务书原表 phase0_revision/Mandelbrot_Research_Revision_Plan.md 为准」。
输出格式见下，fenced block 内为 JSON：{"patches":{"anchor_text":"现稿中要被替换的原句/短语","replacement":"替换后的文字","note":"定位说明"},...}。anchor_text 必须是 README 原文中确实存在的片段（逐字摘录，可短）。"""
 },
}

FILETREE="""phase1_revision/residue_distance_improvement.md（§4 残量-距离界）
phase1_revision/unified_certificate.md（§5 统一定理）
phase1_revision/experiment_report.md（§6 实验方案）
phase1_revision/low_period_verify_mpmath.py（§6 低周期复核脚本）
phase1_revision/low_period_verify_result.log（§6 低周期复核日志）
phase1_revision/formalization_matrix.md（§7 形式化映射）
phase1_revision/gemini_finalcheck_task5.md / task6.md / task7.md / task8.md（§4–§7 Gemini 终审）
phase1_revision/claude_review/improvement_dossier.md（44 条改善补丁全集）
phase1_revision/bicheck/gpt_vs_gemini_reconciliation.md（双向复核对账）"""

def build(bkey,cfg):
    mats="\n\n".join(f"===== 补丁 {i} =====\n{PATCHES[i]}" for i in cfg["patches"])
    return f"""# 任务：README 统稿落地（数学作者，中文）

你是论文作者。终审意见已由你逐条给出 IMPROVE 改善文本并归档。现执行落地：按补丁产出 README 的指定章节最终文本。

## 强制约束
- 不改变任何数学结论、常数、公式、状态判定；补丁只涉及体例、状态表述、结果一览、文件索引、出处。
- 全局符号表（最高优先级）：\n<notation>\n{NOTATION}\n</notation>
- 补丁中的 〔...〕 是对你的取文指令：从素材逐字取定义/陈述展开，最终文本不得残留 〔〕 或方括号编辑说明。
- 不编造文献题名、页码、编译结果或不存在的路径；引用既有文件用下方素材中的真实路径。
- 定理原文素材：\n{THMAB}
- 仓库文件树（真实存在）：\n{FILETREE}

## 当前 README（供定位与风格参照）
<readme>\n{README}\n</readme>

## 本块任务（{bkey}）
{cfg['instr']}

## 相关补丁原文
{mats}

## 输出格式
{("只输出一个 ```block ... ``` fenced block，内含最终文本。" if bkey!="status_fix" else "只输出一个 ```block ... ``` fenced block，内含一个 JSON 对象（见上）。")}
务必收尾。"""

def call(bkey,cfg):
    rp=OUT/f"readme_{bkey}.json"
    if rp.exists():
        try:
            o=json.loads(rp.read_text(encoding="utf-8"))
            if o.get("ok"): print(f"[skip {bkey}]",flush=True); return True
        except Exception: pass
    for k in range(1,3):
        t0=time.time()
        r=chat([{"role":"user","content":build(bkey,cfg)}],effort="xhigh",max_tokens=None,log=True)
        mm=re.search(r"```block\n(.*?)\n```",r.text,re.S)
        tok=int((r.usage or {}).get("completion_tokens") or 0)
        parsed=bool(mm and len(mm.group(1))>150)
        print(f"[{bkey}] try{k} {round(time.time()-t0,1)}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={parsed}",flush=True)
        if parsed:
            body=mm.group(1).strip()
            if bkey=="status_fix":
                try: body=json.loads(re.search(r"\{.*\}",body,re.S).group(0))
                except Exception as e:
                    print("  json parse fail, retry:",e,flush=True); continue
            rp.write_text(json.dumps({"ok":True,"block":bkey,"body":body},ensure_ascii=False,indent=2),encoding="utf-8")
            print(f"  wrote readme_{bkey}.json",flush=True); return True
        (OUT/f"readme_{bkey}.raw.md").write_text(r.text,encoding="utf-8")
    return False

if __name__=="__main__":
    keys=sys.argv[1:] or list(BLOCKS)
    res={}
    for k in keys:
        res[k]=call(k,BLOCKS[k])
    print("SUMMARY:",json.dumps(res,ensure_ascii=False),flush=True)
