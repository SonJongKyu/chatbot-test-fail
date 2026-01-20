# --------------------------------------------------
# File: app/data_processing/run_text_to_chunks.py
# Description: text → chunk JSON 생성 스크립트
# --------------------------------------------------
import json
from pathlib import Path
from app.data_processing.text_chunker import chunk_text

TEXT_DIR = Path("data/documents/processed/texts")
OUT_DIR = Path("data/documents/processed/chunks")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def run():
    for text_path in TEXT_DIR.glob("*.txt"):
        print(f"Processing {text_path.name}")

        text = text_path.read_text(encoding="utf-8")

        chunks = chunk_text(
            text=text,
            chunk_size=800,
            overlap=100
        )

        doc_id = text_path.stem
        doc_out_dir = OUT_DIR / doc_id
        doc_out_dir.mkdir(parents=True, exist_ok=True)

        for idx, chunk in enumerate(chunks):
            out_file = doc_out_dir / f"{idx}.json"
            with open(out_file, "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "id": f"{doc_id}_{idx}",
                        "document_id": doc_id,
                        "chunk_index": idx,
                        "text": chunk,
                        "source_file": text_path.name,
                    },
                    f,
                    ensure_ascii=False,
                    indent=2
                )

        print(f"  -> {len(chunks)} chunks created")


if __name__ == "__main__":
    run()

