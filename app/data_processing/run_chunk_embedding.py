# --------------------------------------------------
# File: app/data_processing/run_chunk_embedding.py
# Description: chunk → embedding 생성 스크립트
# --------------------------------------------------
import json
from pathlib import Path
from app.data_processing.embedding_model import EmbeddingModel

CHUNK_DIR = Path("data/documents/processed/chunks")
OUT_DIR = Path("data/documents/processed/embeddings")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def run():
    model = EmbeddingModel()

    for doc_dir in CHUNK_DIR.iterdir():
        if not doc_dir.is_dir():
            continue

        print(f"Processing document: {doc_dir.name}")

        doc_out_dir = OUT_DIR / doc_dir.name
        doc_out_dir.mkdir(parents=True, exist_ok=True)

        chunk_files = sorted(doc_dir.glob("*.json"))

        texts = []
        metadatas = []

        for chunk_file in chunk_files:
            data = json.loads(chunk_file.read_text(encoding="utf-8"))
            texts.append(data["text"])
            metadatas.append(data)

        embeddings = model.embed(texts)

        for meta, vector in zip(metadatas, embeddings):
            out_file = doc_out_dir / f"{meta['chunk_index']}.json"
            with open(out_file, "w", encoding="utf-8") as f:
                json.dump(
                    {
                        "id": meta["id"],
                        "document_id": meta["document_id"],
                        "chunk_index": meta["chunk_index"],
                        "embedding": vector,
                        "text": meta["text"],
                        "source_file": meta["source_file"],
                    },
                    f,
                    ensure_ascii=False,
                    indent=2
                )

        print(f"  -> {len(embeddings)} embeddings created")


if __name__ == "__main__":
    run()

