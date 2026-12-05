#!/usr/bin/env python3
"""把中文与英文权威 README 渲染为仓库内可读 PDF（weasyprint + Noto CJK）。"""
import sys
from pathlib import Path
import markdown
from weasyprint import HTML

R = Path("/workspace/artifacts_repo/mandelbrot")
O = Path("/workspace/gemini_rest")

CSS = """
@page { size: A4; margin: 18mm 16mm 18mm 16mm;
  @bottom-center { content: counter(page) " / " counter(pages); font-size: 9pt; color: #888; } }
body { font-family: "Noto Sans CJK SC", "Noto Sans", sans-serif; font-size: 10.2pt;
  line-height: 1.62; color: #1a1a1a; }
h1 { font-size: 20pt; color: #10355b; border-bottom: 2px solid #10355b; padding-bottom: 6px; margin-top: 4px; }
h2 { font-size: 14pt; color: #10355b; border-left: 4px solid #2a6fb0; padding-left: 9px; margin-top: 20px; }
h3 { font-size: 11.8pt; color: #234; margin-top: 14px; }
p { margin: 6px 0; }
table { border-collapse: collapse; width: 100%; margin: 10px 0; font-size: 8.6pt; }
th { background: #e8f0f8; color: #10355b; text-align: left; }
th, td { border: 1px solid #b9c9da; padding: 5px 7px; vertical-align: top; }
tr:nth-child(even) td { background: #f6f9fc; }
code { font-family: "Noto Sans Mono CJK SC", monospace; font-size: 8.6pt;
  background: #f2f4f7; padding: 1px 3px; border-radius: 3px; }
pre { background: #f6f8fa; border: 1px solid #d7dee6; border-radius: 5px;
  padding: 10px; font-size: 8pt; overflow-wrap: anywhere; }
pre code { background: none; padding: 0; }
blockquote { border-left: 3px solid #2a6fb0; margin: 8px 0; padding: 4px 12px;
  color: #444; background: #f6f9fc; }
strong { color: #0d2b4a; }
ul, ol { margin: 6px 0 6px 4px; padding-left: 20px; }
li { margin: 3px 0; }
hr { border: none; border-top: 1px solid #d0d8e2; margin: 16px 0; }
"""


def render(md_path: Path, pdf_path: Path, title: str):
    text = md_path.read_text(encoding="utf-8")
    html_body = markdown.markdown(text, extensions=["tables", "fenced_code", "sane_lists"])
    doc = (
        '<!DOCTYPE html><html lang="zh"><head><meta charset="utf-8">'
        f"<title>{title}</title><style>{CSS}</style></head><body>{html_body}</body></html>"
    )
    HTML(string=doc, base_url=str(R)).write_pdf(str(pdf_path))
    print(f"wrote {pdf_path.name}: {pdf_path.stat().st_size} bytes")


def main():
    if len(sys.argv) < 2:
        print("usage: make_pdfs.py <zh|en|both>", file=sys.stderr)
        return 2
    arg = sys.argv[1]
    if arg in ("zh", "both"):
        render(R / "README.md", R / "README.zh.pdf", "oma-research-artifacts — 中文版")
    if arg in ("en", "both"):
        en = R / "README.en.md"  # 英文 PDF 以仓库内权威英文源为唯一渲染源
        render(en, R / "README.en.pdf", "oma-research-artifacts — English Edition")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
