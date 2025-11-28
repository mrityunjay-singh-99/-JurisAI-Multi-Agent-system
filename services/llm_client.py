import os
import logging
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from dotenv import load_dotenv
load_dotenv()

logger = logging.getLogger(__name__)

class LLMClient:
    """Unified async LLM interface for agents."""

    def __init__(self, model_name: str = "gpt-4o-mini", temperature: float = 0.3):
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("OPENAI_API_KEY is missing. Please set it.")

        self.llm = ChatOpenAI(
            model=model_name,
            temperature=temperature,
            api_key=api_key,
        )

    async def generate_response(self, system_prompt: str, user_prompt: str) -> str:
        """Generate a response from the LLM asynchronously."""
        messages = [
            SystemMessage(content=system_prompt),
            HumanMessage(content=user_prompt)
        ]

        try:
            response = await self.llm.agenerate([messages])
            return response.generations[0][0].text
        except Exception as ex:
            logger.error(f"LLM error: {ex}, system_prompt: {system_prompt}, user_prompt: {user_prompt}")
            return "LLM error: unable to generate response."
