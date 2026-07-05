from llm.gemini_provider import GeminiProvider
from llm.groq_provider import GroqProvider


class ProviderFactory:

    _providers = {
        "gemini": GeminiProvider,
        "groq": GroqProvider
    }

    @classmethod
    def get_provider(cls, provider_name: str):

        provider_class = cls._providers.get(provider_name)

        if provider_class is None:
            raise ValueError(
                f"Unsupported provider: {provider_name}"
            )

        return provider_class()