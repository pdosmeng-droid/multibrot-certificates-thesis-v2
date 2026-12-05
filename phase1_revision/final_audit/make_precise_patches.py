#!/usr/bin/env python3
"""L1 精确化：把作者的修正文本 + 当前原文交回作者，产出结构化补丁 {file, anchor, replacement}。

- MATH 修正 -> GPT 精确化（gpt-6.2-astra xhigh）
- REPO 修正 -> Gemini 精确化（gemini-4-hydrogen max）
anchor 必须是当前文件中逐字存在的片段，runner 据此机械替换。
runner 不裁决数学，只做定位校验与写回。
"""
import os, sys, re, json, time
from pathlib import Path

W = Path("/workspace")
FB = W / "final_audit"
REPO = W / "artifacts_repo" / "mandelbrot"
OUT = FB / "resolutions" / "patches"
OUT.mkdir(parents=True, exist_ok=True)


def load_cfg(envfile):
    cfg = {}
    for line in (W / "oma_secrets" / envfile).read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            cfg[k.strip()] = v.strip()
    return cfg


def setup(kind):
    for k in list(os.environ):
        if k.startswith("GPT_"):
            del os.environ[k]
    if kind == "math":
        c = load_cfg("env.gpt_new")
        os.environ["GPT_BASE_URL"] = c["GPT_BASE_URL"]
        os.environ["GPT_API_KEY"] = c["GPT_API_KEY"]
        os.environ["GPT_MODEL"] = "gpt-6.2-astra"
        os.environ["GPT_REASONING_EFFORT"] = "xhigh"
    else:
        c = load_cfg("gemini_env")
        base = c["GEMINI_BASE_URL"].rstrip("/")
        if not base.endswith("/v1"):
            base += "/v1"
        os.environ["GPT_BASE_URL"] = base
        os.environ["GPT_API_KEY"] = c["GEMINI_API_KEY"]
        os.environ["GPT_MODEL"] = c["GEMINI_MODEL"]
        os.environ["GPT_REASONING_EFFORT"] = c["GEMINI_REASONING"]
    os.environ["GPT_STREAM"] = "true"
    os.environ["GPT_TIMEOUT_SEC"] = "900"


# 文件定位映射：问题 location 关键词 -> 实际文件（相对仓库根）
FILE_HINTS = [
    ("residue_distance_improvement", "phase1_revision/residue_distance_improvement.md"),
    ("unified_certificate", "phase1_revision/unified_certificate.md"),
    ("experiment_report", "phase1_revision/experiment_report.md"),
    ("formalization_matrix", "phase1_revision/formalization_matrix.md"),
    ("proof_audit", "phase0_revision/proof_audit.md"),
    ("Revision_Plan", "phase0_revision/Mandelbrot_Research_Revision_Plan.md"),
    ("errata", "phase0_revision/errata.md"),
    ("axiom_audit", "phase0_revision/axiom_audit.txt"),
    ("lean_build", "phase0_revision/lean_build.log"),
    ("README.en.md", "README.en.md"),
    ("README.md", "README.md"),
]
LEAN_EXTS = [".lean"]


def guess_files(item):
    loc = item.get("location", "") + " " + item.get("problem", "")
    files = []
    for kw, f in FILE_HINTS:
        if kw in loc and f not in files:
            files.append(f)
    for m in re.findall(r"([\w]+\.lean)", loc):
        if (m not in files):
            files.append(m)
    return files


def get_current_text(f):
    p = REPO / f
    if not p.exists():
        return ""
    t = p.read_text(encoding="utf-8")
    return t[:12000] if len(t) > 12000 else t


SYSTEM = (
    "你是该论文的作者 / 仓库维护者。终审已提出一条问题，你已给出修正文本。现在请把修正**精确化**为可由程序机械执行的替换补丁。\n"
    "纪律：\n"
    "- anchor 必须是「当前文件片段」中**逐字存在**的连续字符串（可从中间截取，但必须一字不差，含标点/空格/LaTeX）。\n"
    "- replacement 是替换 anchor 后的完整文本；若同一问题需改多处，给多个 op。\n"
    "- 若修正文本本身已含【文件:段落】定位，据此选择 file 与 anchor。\n"
    "- 不要改变数学结论的值；只落实你已给出的修正文本。\n"
    "- 若某处无法给出可靠 anchor（例如原文片段未提供），在 note 里说明，anchor 留空，runner 会跳过并提示人工处理。\n"
)


def extract_json(text):
    for b in re.findall(r"```[^\n]*\n(.*?)```", text, re.S):
        try:
            o = json.loads(b.strip())
            if isinstance(o, dict) and "ops" in o:
                return o
        except Exception:
            pass
    s = text.find("{")
    while s != -1:
        d = 0
        for i in range(s, len(text)):
            if text[i] == "{": d += 1
            elif text[i] == "}":
                d -= 1
                if d == 0:
                    try:
                        o = json.loads(text[s:i+1])
                        if isinstance(o, dict) and "ops" in o:
                            return o
                    except Exception:
                        pass
                    break
        s = text.find("{", s + 1)
    return None


def process(kind):
    setup(kind)
    sys.path.insert(0, "/workspace/goldbach-solver")
    from solver.llm import chat
    sub = "gpt_math" if kind == "math" else "gemini_repo"
    items = json.loads((FB / sub / "todo.json").read_text(encoding="utf-8"))
    responses = {r["id"]: r for r in json.loads((FB / sub / "responses.json").read_text(encoding="utf-8"))}
    effort = os.environ["GPT_REASONING_EFFORT"]
    print(f"channel {os.environ['GPT_MODEL']} effort={effort} items={len(items)}", flush=True)
    stats = {}
    for it in items:
        iid = it["id"]
        rp = OUT / f"{iid}.json"
        if rp.exists():
            try:
                o = json.loads(rp.read_text(encoding="utf-8"))
                if "ops" in o:
                    print(f"[skip {iid}]", flush=True)
                    stats[iid] = len(o["ops"])
                    continue
            except Exception:
                pass
        resp = responses.get(iid, {})
        corr = resp.get("text", "")
        files = guess_files(it)
        cur_map = {f: get_current_text(f) for f in files}
        cur_text = "\n\n".join(f"========== 当前文件 {f} ==========\n{t}" for f, t in cur_map.items())
        prompt = (
            SYSTEM + "\n\n"
            "## 终审问题\n" + json.dumps(it, ensure_ascii=False, indent=2) + "\n\n"
            "## 你此前给出的修正文本\n" + corr + "\n\n"
            "## 当前文件片段（anchor 须从中逐字截取）\n" + (cur_text if cur_text else "（未自动定位到文件，请依据修正文本中的文件名自行给出 file 与 anchor；anchor 用修正文本里引用的原句）") + "\n\n"
            "## 可用文件路径（file 字段用这些相对仓库根的路径）\n" + "\n".join(files) + "\n\n"
            "## 输出格式\n"
            "只输出一个 ```patch ... ``` fenced block，内含 JSON：\n"
            '{"id":"' + iid + '","ops":[{"file":"<相对路径>","anchor":"<当前文件逐字片段>","replacement":"<替换后文本>","note":"<说明>"}]}\n'
            "用中文写 note。务必收尾。"
        )
        ok = False
        for attempt in range(1, 3):
            t0 = time.time()
            try:
                r = chat([{"role": "user", "content": prompt}], effort=effort, max_tokens=None, log=True)
                obj = extract_json(r.text)
                (OUT / f"{iid}.raw.md").write_text(r.text, encoding="utf-8")
                tok = int((r.usage or {}).get("completion_tokens") or 0)
                good = bool(obj and isinstance(obj.get("ops"), list))
                print(f"[{iid}] try{attempt} {round(time.time()-t0,1)}s tok={tok} parsed={good} ops={len(obj['ops']) if obj else 0}", flush=True)
                if good:
                    rp.write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
                    stats[iid] = len(obj["ops"])
                    ok = True
                    break
            except Exception as e:
                print(f"[{iid}] try{attempt} EXC {type(e).__name__}: {e}", flush=True)
        if not ok:
            stats[iid] = -1
    print("\nSTATS:", json.dumps(stats, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    process(sys.argv[1] if len(sys.argv) > 1 else "math")
