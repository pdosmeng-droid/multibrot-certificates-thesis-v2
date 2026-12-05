#!/usr/bin/env python3
import json, shutil
from pathlib import Path
W=Path('/workspace'); FB=W/'final_audit'; REPO=W/'artifacts_repo'/'mandelbrot'
RD=FB/'resolutions'/'refined'; BAK=FB/'resolutions'/'backups'
applied=[]; failed=[]
byfile={}
for p in sorted(RD.glob('*.json')):
    o=json.load(open(p,encoding='utf-8')); iid=o.get('id',p.stem)
    for idx,op in enumerate(o.get('ops',[])):
        f=(op.get('file') or '').strip(); a=(op.get('anchor') or ''); r=op.get('replacement')
        if f and a and r is not None and (REPO/f).exists():
            byfile.setdefault(f,[]).append((iid,idx,a,r))
for f,ops in byfile.items():
    fp=REPO/f; text=fp.read_text(encoding='utf-8')
    bak=BAK/f.replace('/','__')
    if not bak.exists(): shutil.copy(fp,bak)
    for iid,idx,a,r in ops:
        cnt=text.count(a)
        if cnt==1:
            text=text.replace(a,r,1); applied.append({'id':iid,'idx':idx,'file':f})
        else:
            failed.append({'id':iid,'idx':idx,'file':f,'cnt':cnt})
    fp.write_text(text,encoding='utf-8')
    print(f"[{f}] {len(ops)} op",flush=True)
(FB/'resolutions'/'applied_refined.json').write_text(json.dumps({'applied':applied,'failed':failed},ensure_ascii=False,indent=2),encoding='utf-8')
print(f"\n应用 {len(applied)} / 失败 {len(failed)}")
for x in failed: print("  FAIL",x)
