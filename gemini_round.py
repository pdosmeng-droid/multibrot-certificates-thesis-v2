#!/usr/bin/env python3
"""Gemini 攻坚轮：读 prompt 文件，用 Gemini Max 通道调用，结果写入 out 文件。
与 GPT 通道完全隔离（复用 gemini_task 的自包含客户端）。"""
import sys, time
from pathlib import Path
sys.path.insert(0, "/workspace")
from gemini_task import chat, SYSTEM

def main():
    if len(sys.argv) < 3:
        print("usage: gemini_round.py <prompt.md> <out.md> [max_tokens]", file=sys.stderr)
        return 2
    prompt = Path(sys.argv[1]).read_text(encoding="utf-8")
    out = Path(sys.argv[2])
    max_tokens = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    t0 = time.time()
    try:
        r = chat(
            [{"role": "system", "content": SYSTEM},
             {"role": "user", "content": prompt}],
            max_tokens=max_tokens,
            effort="max",
        )
    except Exception as e:
        print(f"FAIL type={type(e).__name__} msg={str(e)[:500]} elapsed={round(time.time()-t0,1)}s")
        return 1
    out.write_text(r.text, encoding="utf-8")
    print(f"OK chars={len(r.text)} out_tokens={r.usage.get('completion_tokens')} "
          f"ttfb={r.ttfb}s elapsed={round(time.time()-t0,1)}s attempts={r.attempts} model={r.model}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
