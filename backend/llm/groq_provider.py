import groq

from llm.base_provider import BaseProvider
from llm.exceptions import (
    ProviderRateLimitError,
    ProviderTimeoutError,
    ProviderUnavailableError,
)
from services.groq_service import ask_groq


class GroqProvider(BaseProvider):

    def generate(self, prompt: str) -> str:

        try:
            return ask_groq(prompt)

        except groq.RateLimitError as error:
            raise ProviderRateLimitError(
                "Groq rate limit exceeded"
            ) from error

        except groq.APITimeoutError as error:
            raise ProviderTimeoutError(
                "Groq request timed out"
            ) from error

        except (
            groq.APIConnectionError,
            groq.InternalServerError
        ) as error:
            raise ProviderUnavailableError(
                "Groq is temporarily unavailable"
            ) from error