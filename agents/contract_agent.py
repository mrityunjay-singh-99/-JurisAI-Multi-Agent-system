# app/agents/contract_agent.py

from app.services.llm_client import LLMClient
from app.utils.prompt_templates import contract_review_prompt


class ContractReviewAgent:
    def __init__(self):
        self.llm = LLMClient()

    async def run(self, contract_text: str):
        prompt = contract_review_prompt.format(contract_text=contract_text)

        response = await self.llm.generate_response(
            system_prompt="You are a legal contract analysis agent.",
            user_prompt=prompt,
        )

        return response
