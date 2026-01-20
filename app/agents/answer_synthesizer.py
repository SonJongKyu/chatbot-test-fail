# --------------------------------------------------
# File: app/agents/answer_synthesizer.py
# Description: 선택된 근거를 기반으로 최종 답변 생성
# --------------------------------------------------
from app.llm.llama_client import LlamaClient


class AnswerSynthesizer:
    def __init__(self, llm: LlamaClient):
        self.llm = llm

    def synthesize(self, question: str, evidence: str) -> str:
        prompt = f"""
너는 법령 기반 RAG 시스템의 정리 전용 AI다.
아래 [근거]에 있는 내용만 사용해서
[질문]에 답하라.

[규칙]
- [근거]에 없는 내용 추가 금지
- 반드시 [근거]에 있는 내용만 사용
- 추측 금지
- 법령/사실 왜곡 금지
- 자연스러운 문장으로 정리
- 여러 근거가 있으면 종합해서 설명
- 한두 문장으로 명확하게 답변

[질문]
{question}

[근거]
{evidence}

[출력]
최종 답변만 출력
"""
        return self.llm.generate(prompt)

