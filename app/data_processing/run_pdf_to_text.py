# --------------------------------------------------
# File: app/data_processing/run_pdf_to_text.py
# Description: raw PDF → processed text 변환 스크립트
# --------------------------------------------------
from pathlib import Path
from app.data_processing.pdf_loader import load_pdf_text

RAW_DIR = Path("data/documents/raw")
OUT_DIR = Path("data/documents/processed/texts")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def run():
    for pdf_path in RAW_DIR.glob("*.pdf"):
        print(f"Processing {pdf_path.name}")

        text = load_pdf_text(str(pdf_path))

        out_file = OUT_DIR / f"{pdf_path.stem}.txt"
        with open(out_file, "w", encoding="utf-8") as f:
            f.write(text)

        print(f"  -> saved: {out_file.name}")


if __name__ == "__main__":
    run()

