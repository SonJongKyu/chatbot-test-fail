# --------------------------------------------------
# File: app/data_processing/text_chunker.py
# Description: 길이 기반 텍스트 청킹 유틸리티
# --------------------------------------------------
from typing import List


def chunk_text(
    text: str,
    chunk_size: int = 800,
    overlap: int = 100
) -> List[str]:
    """
    길이 기준 텍스트 분할
    - chunk_size: 한 청크의 최대 문자 수
    - overlap: 이전 청크와 겹치는 문자 수
    """
    chunks = []
    start = 0
    length = len(text)

    while start < length:
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk.strip())

        start = end - overlap
        if start < 0:
            start = 0

    return chunks

