from abc import ABC, abstractmethod


class BaseProvider(ABC):
    """
    Common contract for all LLM providers.
    """

    @abstractmethod
    def generate(self, prompt: str) -> str:
        pass