from services.gemini_service import ask_gemini
from llm.base_provider import BaseProvider


class GeminiProvider(BaseProvider):
    """
    Gemini implementation of the LLM provider contract.
    """

    def generate(self, prompt: str) -> str:
        return ask_gemini(prompt)

