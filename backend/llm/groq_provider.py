import groq

from llm.base_provider import BaseProvider

from llm.exceptions import (
    ProviderRateLimitError,
    ProviderTimeoutError,
    ProviderUnavailableError,
    ProviderAuthenticationError,
    ProviderInvalidRequestError,
)

from services.groq_service import ask_groq


class GroqProvider(BaseProvider):
    """
    Groq implementation of the LLM provider contract.

    Converts Groq SDK-specific errors into
    provider-independent custom exceptions.
    """

    def generate(self, prompt: str) -> str:

        try:
            return ask_groq(prompt)

        # =================================================
        # RATE LIMIT
        # RETRY -> FALLBACK
        # =================================================
        except groq.RateLimitError as error:
            raise ProviderRateLimitError(
                "Groq rate limit exceeded"
            ) from error

        # =================================================
        # TIMEOUT
        # RETRY -> FALLBACK
        # =================================================
        except groq.APITimeoutError as error:
            raise ProviderTimeoutError(
                "Groq request timed out"
            ) from error

        # =================================================
        # AUTHENTICATION
        # NO RETRY -> FALLBACK
        # =================================================
        except groq.AuthenticationError as error:
            raise ProviderAuthenticationError(
                "Groq authentication failed"
            ) from error

        # =================================================
        # INVALID REQUEST
        # NO RETRY -> FALLBACK
        # =================================================
        except (
            groq.BadRequestError,
            groq.NotFoundError,
            groq.UnprocessableEntityError,
        ) as error:
            raise ProviderInvalidRequestError(
                "Groq rejected the request"
            ) from error

        # =================================================
        # TEMPORARY PROVIDER FAILURE
        # RETRY -> FALLBACK
        # =================================================
        except (
            groq.APIConnectionError,
            groq.InternalServerError,
        ) as error:
            raise ProviderUnavailableError(
                "Groq is temporarily unavailable"
            ) from error