from pathlib import Path
from pypdf import PdfReader

RAW = Path("data/raw")
OUT = Path("data/text")
OUT.mkdir(parents=True, exist_ok=True)

for pdf in sorted(RAW.glob("*.pdf")):
    reader = PdfReader(pdf)
    parts = []
    for i, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or "").strip()
        parts.append(f"[[PAGE {i}]]\n{text}")
    (OUT / f"{pdf.stem}.txt").write_text("\n\n".join(parts), encoding="utf-8")
    print(f"{pdf.name}: {len(reader.pages)} pages, {sum(len(p) for p in parts)} chars")
