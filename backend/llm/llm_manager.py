from llm.provider_factory import ProviderFactory


class LLMManager:
    """
    Central manager responsible for interacting with LLM providers.
    """

    def __init__(self, provider_name: str = "groq"):
        self.provider = ProviderFactory.get_provider(provider_name)

    def generate(self, prompt: str) -> str:
        return self.provider.generate(prompt)