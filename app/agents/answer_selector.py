# --------------------------------------------------
# File: app/agents/answer_selector.py
# Description: 검색 결과 중 답변 후보 선택
# --------------------------------------------------
from app.llm.llama_client import LlamaClient


class AnswerSelector:
    def __init__(self, llm: LlamaClient):
        self.llm = llm

    def select(self, question: str, search_results: str) -> str:
        """
        search_results: milvus_search Tool이 반환한 문자열
        """

        prompt = f"""
너는 법령 검색 결과 중에서
질문에 답하기 위해 필요한 근거 문단들을 선별하는 AI다.

[출력 규칙]
- 반드시 검색 결과에 포함된 문단 중 하나만 출력
- 검색 결과에 없는 정보 생성 금지
- 선택 불가 시: "검색 결과에서 답을 찾을 수 없음"

[질문]
{question}

[검색 결과]
{search_results}

[출력]
선택된 문단 그대로 출력
"""

        return self.llm.generate(prompt)

