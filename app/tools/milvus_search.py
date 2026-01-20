# --------------------------------------------------
# File: app/tools/milvus_search.py
# Description: Milvus 벡터 검색 Tool
# --------------------------------------------------
from app.tools.base import BaseTool
from app.data_processing.milvus_client import MilvusClient
from app.data_processing.embedding_model import EmbeddingModel


class MilvusSearchTool(BaseTool):
    name = "milvus_search"
    description = "문서 벡터 검색 (Milvus)"

    def __init__(self, top_k: int = 5):
        self.client = MilvusClient()
        self.embedder = EmbeddingModel()
        self.top_k = top_k

    def run(self, query: str) -> str:
        # 1. query → embedding
        query_vector = self.embedder.embed([query])[0]

        # 2. Milvus search
        results = self.client.search(
            query_embedding=query_vector,
            top_k=self.top_k,
        )

        # 3. 문자열로 반환 (Agent가 읽기 쉽게)
        blocks = []
        for idx, r in enumerate(results):
            blocks.append(
                f"""
    [근거 {idx+1}]
    문서: {r['document_id']}
    유사도: {r['score']:.4f}
    내용:
    {r['text']}
    """.strip()
            )

        return "\n\n".join(blocks)

