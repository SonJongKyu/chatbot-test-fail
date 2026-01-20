# --------------------------------------------------
# File: app/data_processing/milvus_client.py
# Description: Milvus 연결, 컬렉션 관리, 벡터 검색
# --------------------------------------------------

from pymilvus import (
    connections,
    FieldSchema,
    CollectionSchema,
    DataType,
    Collection,
    utility,
)


class MilvusClient:
    def __init__(
        self,
        host: str = "localhost",
        port: str = "19530",
        collection_name: str = "document_embeddings",
        dim: int = 1024,  # BGE-M3 embedding dimension
    ):
        self.collection_name = collection_name
        self.dim = dim

        # Milvus 연결
        connections.connect(
            alias="default",
            host=host,
            port=port,
        )

        # 컬렉션 없으면 생성
        if not utility.has_collection(collection_name):
            self._create_collection()

        # 컬렉션 로드
        print("[DEBUG] has_collection =", utility.has_collection(collection_name))
        self.collection = Collection(collection_name)
        print("[DEBUG] num_entities =", self.collection.num_entities)
        self.collection.load()

    # --------------------------------------------------
    # 컬렉션 생성
    # --------------------------------------------------
    def _create_collection(self):
        fields = [
            FieldSchema(
                name="id",
                dtype=DataType.VARCHAR,
                max_length=200,
                is_primary=True,
                auto_id=False,
            ),
            FieldSchema(
                name="embedding",
                dtype=DataType.FLOAT_VECTOR,
                dim=self.dim,
            ),
            FieldSchema(
                name="document_id",
                dtype=DataType.VARCHAR,
                max_length=100,
            ),
            FieldSchema(
                name="chunk_index",
                dtype=DataType.INT64,
            ),
            FieldSchema(
                name="text",
                dtype=DataType.VARCHAR,
                max_length=2000,
            ),
        ]

        schema = CollectionSchema(
            fields=fields,
            description="Document embeddings",
        )

        collection = Collection(
            name=self.collection_name,
            schema=schema,
        )

        # 벡터 인덱스 생성 (HNSW + Inner Product)
        collection.create_index(
            field_name="embedding",
            index_params={
                "metric_type": "IP",
                "index_type": "HNSW",
                "params": {
                    "M": 8,
                    "efConstruction": 64,
                },
            },
        )

    # --------------------------------------------------
    # 데이터 삽입 (Insert 전용)
    # --------------------------------------------------
    def insert(self, records: list[dict]):
        """
        records 예시:
        {
            "id": "doc1_0",
            "embedding": [...],
            "document_id": "doc1",
            "chunk_index": 0,
            "text": "..."
        }
        """
        self.collection.insert(records)
        self.collection.flush()

    # --------------------------------------------------
    # 검색 메서드 (Search 전용)
    # --------------------------------------------------
    def search(
        self,
        query_embedding: list[float],
        top_k: int = 5,
    ) -> list[dict]:
        """
        query_embedding: 단일 쿼리 벡터
        return: score 포함 검색 결과 리스트
        """

        results = self.collection.search(
            data=[query_embedding],
            anns_field="embedding",
            param={
                "metric_type": "IP",
                "params": {"ef": 64},
            },
            limit=top_k,
            output_fields=[
                "document_id",
                "chunk_index",
                "text",
            ],
        )

        hits = []
        for hit in results[0]:
            hits.append(
                {
                    "score": hit.score,
                    "document_id": hit.entity.get("document_id"),
                    "chunk_index": hit.entity.get("chunk_index"),
                    "text": hit.entity.get("text"),
                }
            )

        return hits
