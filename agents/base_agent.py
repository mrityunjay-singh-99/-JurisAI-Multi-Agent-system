from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.runnables.history import RunnableWithMessageHistory
from langchain_core.chat_history import InMemoryChatMessageHistory


class BaseAgent:
    def __init__(self, name: str, system_prompt: str):
        self.name = name
        self.system_prompt = system_prompt

        # LLM
        self.llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.3
        )

        # Memory
        self.history = InMemoryChatMessageHistory()

        # Wrap LLM with memory support
        self.chain = RunnableWithMessageHistory(
            self.llm,
            lambda _: self.history
        )

    def process(self, input_text: str) -> str:
        messages = [
            SystemMessage(content=self.system_prompt),
            HumanMessage(content=input_text)
        ]

        result = self.chain.invoke(messages)
        return result.content
