# --------------------------------------------------
# File: app/data_processing/run_store_embeddings.py
# Description: embedding JSON → Milvus 저장
# --------------------------------------------------
import json
from pathlib import Path
from app.data_processing.milvus_client import MilvusClient

EMBEDDING_DIR = Path("data/documents/processed/embeddings")

def run():
    client = MilvusClient()

    total = 0

    for doc_dir in EMBEDDING_DIR.iterdir():
        if not doc_dir.is_dir():
            continue

        print(f"Storing document: {doc_dir.name}")

        records = []

        for file in doc_dir.glob("*.json"):
            data = json.loads(file.read_text(encoding="utf-8"))

            records.append({
                "id": data["id"],
                "embedding": data["embedding"],
                "document_id": data["document_id"],
                "chunk_index": data["chunk_index"],
                "text": data["text"],
            })

        if records:
            client.insert(records)
            total += len(records)
            print(f"  -> {len(records)} vectors stored")

    print(f"\n✅ Total vectors stored: {total}")


if __name__ == "__main__":
    run()

