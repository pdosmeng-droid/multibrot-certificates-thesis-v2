#!/usr/bin/env python3
"""让 Gemini 整体通读 public 仓库，产出仓库全局认知档案，供后续 REPO 问题抗辩/认可时引用。"""
import os, sys, re, json, time
from pathlib import Path
W = Path("/workspace"); REPO = W/"artifacts_repo"/"mandelbrot"
OUT = W/"final_audit"/"gemini_repo"; OUT.mkdir(parents=True,exist_ok=True)
for line in (W/"oma_secrets"/"gemini_env").read_text().splitlines():
    line=line.strip()
    if line and not line.startswith('#') and '=' in line:
        k,v=line.split('=',1); os.environ[k]=v
base=os.environ['GEMINI_BASE_URL'].rstrip('/')
if not base.endswith('/v1'): base+='/v1'
os.environ['GPT_BASE_URL']=base
os.environ['GPT_API_KEY']=os.environ['GEMINI_API_KEY']
os.environ['GPT_MODEL']=os.environ['GEMINI_MODEL']
os.environ['GPT_REASONING_EFFORT']=os.environ['GEMINI_REASONING']
os.environ['GPT_STREAM']='true'; os.environ['GPT_TIMEOUT_SEC']='900'
sys.path.insert(0,'/workspace/goldbach-solver')
from solver.llm import chat

def rd(rel):
    p=REPO/rel
    return p.read_text(encoding='utf-8') if p.exists() else '[缺失] '+rel

# 组装仓库全局材料（文件树 + README 中英 + 关键清单 + 各子目录说明）
import subprocess
tree=subprocess.run(['find','.', '-type','f','-not','-path','./.git/*'],cwd=REPO,capture_output=True,text=True).stdout
parts=[
 "========== 仓库完整文件树 ==========\n"+tree,
 "========== README.md（中文权威入口）==========\n"+rd('README.md'),
 "========== README.en.md（英文版）==========\n"+rd('README.en.md'),
 "========== 交付目录 README ==========\n"+rd('phase1_revision/README.md'),
 "========== 统稿落地说明（landing 脚本目录）==========\n"+rd('phase1_revision/claude_review/landing/notation.md'),
 "========== 双向复核对账 ==========\n"+rd('phase1_revision/bicheck/gpt_vs_gemini_reconciliation.md')[:8000],
 "========== 改善补丁对账头部 ==========\n"+rd('phase1_revision/claude_review/improvement_dossier.md')[:6000],
]
material="\n\n".join(parts)
print("material chars:",len(material),flush=True)

prompt="""# 任务：作为公开仓库维护者，整体通读并掌握这个 public 仓库

你是该公开研究仓库的维护者（Gemini）。 Claude 终审者接下来会对仓库提出 REPO 类问题（仓库组织、README 描述、状态表述、中英一致性、链接、文件索引、PDF、体例、可复现性），你需要基于对仓库的整体认知来判断接受还是抗辩。因此请先**完整通读**下面给出的整个 public 仓库材料。

通读目标（形成你的仓库全局认知）：
1. 仓库的定位、权威入口是哪一个文件、各子目录（phase0_revision / phase1_revision / bicheck / claude_review / landing）的职责。
2. README 中英两版的章节结构、状态分级表述、文件索引、参考文献、主要结果一览。
3. 交付文件清单：§4–§7 四份定稿、低周期数值认证脚本/日志、Gemini 终审四份、44 条改善补丁全集与统稿落地产物。
4. 已完成的处置：密钥脱敏与 git 历史清理、44 条补丁统稿落地、中英 PDF 渲染、双向复核闭环。
5. 仓库当前git状态（提交 head、是否干净）——按材料所述记录。
6. 中英 README 的对应情况、已自述的边界声明。

## 输出
只输出一个 ```repo_manifest ... ``` fenced block，内含一份**仓库全局认知档案**（Markdown），结构：
- 「仓库定位与入口」
- 「目录职责表」
- 「关键文件及状态表」（路径 | 作用 | 当前状态/边界）
- 「已完成处置清单」
- 「中英 README 对应情况」
- 「已知敏感/边界事项」
- 「我对仓库的整体判断」（一句话：整体是否自洽、哪些地方最可能被终审质疑）

这份档案是你后续判断 REPO 问题的事实基础，请如实、具体，不编造材料中没有的内容。务必收尾。
"""+"\n\n## 仓库全文材料\n"+material

outf=OUT/"repo_manifest.md"
for k in range(1,3):
    if outf.exists() and len(outf.read_text(encoding='utf-8'))>500:
        print("[skip] manifest exists",flush=True); break
    t0=time.time()
    try:
        r=chat([{"role":"user","content":prompt}],effort=os.environ['GPT_REASONING_EFFORT'],max_tokens=None,log=True)
        mm=re.search(r"```repo_manifest\n(.*?)\n```",r.text,re.S)
        tok=int((r.usage or {}).get('completion_tokens') or 0)
        print(f"try{k} {round(time.time()-t0,1)}s ttfb={r.ttfb}s tok={tok} chars={len(r.text)} parsed={bool(mm)}",flush=True)
        if mm:
            outf.write_text(mm.group(1).strip(),encoding='utf-8')
            print("WROTE",outf,flush=True); break
        (OUT/"repo_manifest.raw.md").write_text(r.text,encoding='utf-8')
    except Exception as e:
        print(f"try{k} EXC {type(e).__name__}: {e}",flush=True)
