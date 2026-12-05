#!/usr/bin/env python3
"""把中文 README 落地四块翻译为英文，供 README.en.md 同步（分块抗截断）。"""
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
EN=(W/"artifacts_repo"/"mandelbrot"/"README.en.md").read_text(encoding="utf-8")
def cn(k): return json.loads((OUT/f"readme_{k}.json").read_text(encoding="utf-8"))["body"]

TASKS={
 "en_results": "Translate the following Chinese README section " + cn("results_table") + "\nInto faithful academic English. Keep all LaTeX, Markdown links [text](path), table structure, headings, and math constants EXACTLY. Only translate prose. Output in a ```block fence.",
 "en_refs": "Translate the following Chinese references section into academic English, keeping all links/URLs, journal names, arXiv ids, and years EXACTLY:\n" + cn("references") + "\nOutput in a ```block fence.",
 "en_index": "Translate the following Chinese README file-index section into English. Keep relative paths in backticks EXACTLY and table structure. Only translate prose:\n" + cn("file_index") + "\nOutput in a ```block fence.",
 "en_status": ("Translate these three Chinese README fixes into English fixes for the English README. For each, provide anchor_text = the EXACT English phrase currently in README.en.md matching the meaning, and replacement = English replacement. "
   "English README relevant lines: \n"
   "§7 row: 'Complete mapping table of \"Paper Theorem — Lean Declaration — Mathematical Object — Unverified Premises,\" auditing the actual coverage and axiom policy of 6 declarations; accurately cites the 7 passing Lean builds without overclaiming full formalization.'\n"
   "20-field phrase: '20-field logging schema'\n"
   "Chinese fixes:\n"+json.dumps(cn("status_fix"),ensure_ascii=False)+"\n"
   "Output a ```block fence containing JSON: {\"patches\":[{\"anchor_text\":...,\"replacement\":...,\"note\":...},...]}. anchor_text must be verbatim from the English README lines above."),
}

def call(key):
    rp=OUT/f"{key}.json"
    if rp.exists():
        try:
            if json.loads(rp.read_text(encoding="utf-8")).get("ok"): print(f"[skip {key}]",flush=True); return True
        except Exception: pass
    for k in range(1,4):
        t0=time.time()
        r=chat([{"role":"user","content":TASKS[key]}],effort="xhigh",max_tokens=None,log=True)
        mm=re.search(r"```block\n(.*?)\n```",r.text,re.S)
        tok=int((r.usage or {}).get("completion_tokens") or 0)
        body=mm.group(1).strip() if mm else ""
        ok=bool(body)
        if key=="en_status" and ok:
            try: body=json.loads(re.search(r"\{.*\}",body,re.S).group(0))
            except Exception as e: ok=False; print("  json fail",e,flush=True)
        print(f"[{key}] try{k} {round(time.time()-t0,1)}s tok={tok} parsed={bool(mm)} ok={ok} chars={len(str(body))}",flush=True)
        if ok:
            rp.write_text(json.dumps({"ok":True,"body":body},ensure_ascii=False,indent=2),encoding="utf-8")
            return True
    return False

if __name__=="__main__":
    res={k:call(k) for k in TASKS}
    print("SUMMARY:",json.dumps(res,ensure_ascii=False),flush=True)
