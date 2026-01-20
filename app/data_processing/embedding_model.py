# --------------------------------------------------
# File: app/data_processing/embedding_model.py
# Description: 로컬 임베딩 모델 래퍼 (BGE-M3)
# --------------------------------------------------
from sentence_transformers import SentenceTransformer


class EmbeddingModel:
    def __init__(
        self,
        model_name: str = "BAAI/bge-m3"
    ):
        self.model = SentenceTransformer(model_name)

    def embed(self, texts: list[str]) -> list[list[float]]:
        """
        여러 텍스트를 벡터로 변환 (dense embedding)
        """
        embeddings = self.model.encode(
            texts,
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )
        return embeddings.tolist()

