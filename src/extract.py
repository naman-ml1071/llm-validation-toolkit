from pathlib import Path
import re
import pymupdf

RAW = Path("data/raw")
OUT = Path("data/text")
OUT.mkdir(parents=True, exist_ok=True)


def clean(text):
    text = text.replace("\\n", "\n")          # literal backslash-n -> real newline
    text = text.replace("`", "Rs.")           # rupee sign extracted as backtick
    text = re.sub(r"[ \t]+", " ", text)       # collapse runs of spaces
    text = re.sub(r"\n\s*\n+", "\n", text)    # drop blank-line runs
    return text.strip()


for pdf in sorted(RAW.glob("*.pdf")):
    doc = pymupdf.open(pdf)
    parts = []
    for i, page in enumerate(doc, start=1):
        parts.append(f"[[PAGE {i}]]\n{clean(page.get_text())}")
    (OUT / f"{pdf.stem}.txt").write_text("\n\n".join(parts), encoding="utf-8")
    print(f"{pdf.name}: {len(doc)} pages, {sum(len(p) for p in parts)} chars")
