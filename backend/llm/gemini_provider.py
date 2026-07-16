from google.genai import errors

from services.gemini_service import ask_gemini
from llm.base_provider import BaseProvider

from llm.exceptions import (
    ProviderRateLimitError,
    ProviderTimeoutError,
    ProviderUnavailableError,
    ProviderAuthenticationError,
    ProviderInvalidRequestError,
)


class GeminiProvider(BaseProvider):
    """
    Gemini implementation of the LLM provider contract.

    Converts Google GenAI SDK errors into
    provider-independent custom exceptions.
    """

    def generate(self, prompt: str) -> str:

        try:
            return ask_gemini(prompt)

        # =================================================
        # GOOGLE GENAI API ERROR
        # =================================================
        except errors.APIError as error:

            status_code = getattr(
                error,
                "code",
                None
            )

            # ---------------------------------------------
            # AUTHENTICATION / PERMISSION
            # NO RETRY -> FALLBACK
            # ---------------------------------------------
            if status_code in (401, 403):
                raise ProviderAuthenticationError(
                    "Gemini authentication or "
                    "permission failed"
                ) from error

            # ---------------------------------------------
            # RATE LIMIT / QUOTA
            # RETRY -> FALLBACK
            # ---------------------------------------------
            if status_code == 429:
                raise ProviderRateLimitError(
                    "Gemini rate limit or "
                    "quota exceeded"
                ) from error

            # ---------------------------------------------
            # TIMEOUT
            # RETRY -> FALLBACK
            # ---------------------------------------------
            if status_code in (408, 504):
                raise ProviderTimeoutError(
                    "Gemini request timed out"
                ) from error

            # ---------------------------------------------
            # INVALID REQUEST
            # NO RETRY -> FALLBACK
            # ---------------------------------------------
            if status_code in (
                400,
                404,
                405,
                409,
                422
            ):
                raise ProviderInvalidRequestError(
                    "Gemini rejected the request"
                ) from error

            # ---------------------------------------------
            # PROVIDER / SERVER FAILURE
            # RETRY -> FALLBACK
            # ---------------------------------------------
            if (
                status_code is not None
                and status_code >= 500
            ):
                raise ProviderUnavailableError(
                    "Gemini is temporarily unavailable"
                ) from error

            # ---------------------------------------------
            # OTHER GEMINI API FAILURE
            # ---------------------------------------------
            raise ProviderUnavailableError(
                "Gemini API request failed"
            ) from error