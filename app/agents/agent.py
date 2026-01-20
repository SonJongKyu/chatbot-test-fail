from app.agents.base import BaseAgent
from app.agents.answer_selector import AnswerSelector
from app.agents.answer_synthesizer import AnswerSynthesizer

class Agent(BaseAgent):
    def __init__(self, planner, executor, memory, llm):
        self.planner = planner
        self.executor = executor
        self.memory = memory
        self.selector = AnswerSelector(llm)
        self.synthesizer = AnswerSynthesizer(llm)

    def run(self, user_input: str) -> str:
        context = self.memory.get()
        plan = self.planner.plan(user_input, context)
        print("[DEBUG] plan =", plan)

        # 검색이 필요 없는 경우
        if plan.action == "response":
            self.memory.add(user_input, plan.content)
            return plan.content or ""
        
        # 검색 Tool 실행
        search_results = self.executor.execute(plan)
        print("[DEBUG] search_results preview:\n", search_results[:800])

        # 검색 결과 중 근거 선택
        selected_evidence = self.selector.select(
            question=user_input,
            search_results=search_results,
        )
        print("[DEBUG] selected_evidence:\n", selected_evidence)

        # 답변 정리
        final_answer = self.synthesizer.synthesize(
            question=user_input,
            evidence=selected_evidence,
        )

        self.memory.add(user_input, final_answer)
        return final_answer
