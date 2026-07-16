import time

from llm.provider_factory import ProviderFactory

from llm.exceptions import (
    ProviderRateLimitError,
    ProviderTimeoutError,
    ProviderUnavailableError,
    ProviderAuthenticationError,
    ProviderInvalidRequestError,
)


class LLMManager:
    """
    Central manager responsible for interacting
    with LLM providers.

    Features:
    - Primary provider selection
    - Smart retry handling
    - Automatic provider fallback
    - Exponential backoff
    - No blind retry for permanent failures
    - Final controlled failure
    """

    def __init__(
        self,
        provider_name: str = "groq",
        max_retries: int = 1,
        retry_delay: float = 1.0
    ):
        self.primary_provider_name = (
            provider_name.lower().strip()
        )

        self.max_retries = max_retries
        self.retry_delay = retry_delay

        # If Groq fails -> try Gemini
        # If Gemini fails -> try Groq
        self.fallback_map = {
            "groq": ["gemini"],
            "gemini": ["groq"]
        }


    # =====================================================
    # GENERATE RESPONSE
    # =====================================================

    def generate(
        self,
        prompt: str
    ) -> str:

        provider_names = [
            self.primary_provider_name,
            *self.fallback_map.get(
                self.primary_provider_name,
                []
            )
        ]

        errors = []

        # Try primary first,
        # then fallback providers
        for provider_name in provider_names:

            # =================================================
            # STEP 1: INITIALIZE PROVIDER
            # =================================================

            try:
                provider = (
                    ProviderFactory.get_provider(
                        provider_name
                    )
                )

            except Exception as exc:
                error_message = (
                    f"{provider_name} provider "
                    f"initialization failed: {exc}"
                )

                errors.append(error_message)

                print(
                    f"[LLMManager] "
                    f"{error_message}"
                )

                # Provider cannot even start.
                # Move directly to fallback.
                continue


            # max_retries=1 means:
            #
            # Attempt 1
            # +
            # One retry
            #
            # Total = 2 attempts

            total_attempts = (
                self.max_retries + 1
            )


            # =================================================
            # STEP 2: CALL CURRENT PROVIDER
            # =================================================

            for attempt in range(
                1,
                total_attempts + 1
            ):

                try:
                    print(
                        f"[LLMManager] "
                        f"Provider={provider_name} "
                        f"Attempt={attempt}/"
                        f"{total_attempts}"
                    )

                    response = provider.generate(
                        prompt
                    )


                    # -----------------------------------------
                    # EMPTY RESPONSE
                    #
                    # Treat as non-retryable because blindly
                    # repeating the same malformed/empty
                    # response is not guaranteed to help.
                    # -----------------------------------------

                    if (
                        response is None
                        or not str(response).strip()
                    ):
                        raise ProviderInvalidRequestError(
                            "Provider returned "
                            "an empty response"
                        )


                    print(
                        f"[LLMManager] "
                        f"{provider_name} succeeded"
                    )

                    return response


                # =================================================
                # RETRYABLE ERROR
                # RATE LIMIT
                # =================================================

                except ProviderRateLimitError as exc:

                    error_message = (
                        f"{provider_name} "
                        f"rate limit failure "
                        f"on attempt {attempt}: "
                        f"{exc}"
                    )

                    errors.append(
                        error_message
                    )

                    print(
                        f"[LLMManager] "
                        f"{error_message}"
                    )


                    # Retry only if another
                    # attempt remains
                    if attempt < total_attempts:

                        self._wait_before_retry(
                            provider_name=provider_name,
                            attempt=attempt
                        )

                        continue


                    # No attempts remain.
                    # Exit current provider loop
                    # and move to fallback.
                    break


                # =================================================
                # RETRYABLE ERROR
                # TIMEOUT
                # =================================================

                except ProviderTimeoutError as exc:

                    error_message = (
                        f"{provider_name} "
                        f"timeout failure "
                        f"on attempt {attempt}: "
                        f"{exc}"
                    )

                    errors.append(
                        error_message
                    )

                    print(
                        f"[LLMManager] "
                        f"{error_message}"
                    )


                    if attempt < total_attempts:

                        self._wait_before_retry(
                            provider_name=provider_name,
                            attempt=attempt
                        )

                        continue


                    break


                # =================================================
                # RETRYABLE ERROR
                # PROVIDER UNAVAILABLE
                # =================================================

                except ProviderUnavailableError as exc:

                    error_message = (
                        f"{provider_name} "
                        f"unavailable "
                        f"on attempt {attempt}: "
                        f"{exc}"
                    )

                    errors.append(
                        error_message
                    )

                    print(
                        f"[LLMManager] "
                        f"{error_message}"
                    )


                    if attempt < total_attempts:

                        self._wait_before_retry(
                            provider_name=provider_name,
                            attempt=attempt
                        )

                        continue


                    break


                # =================================================
                # NON-RETRYABLE ERROR
                # AUTHENTICATION
                # =================================================

                except ProviderAuthenticationError as exc:

                    error_message = (
                        f"{provider_name} "
                        f"authentication failure: "
                        f"{exc}"
                    )

                    errors.append(
                        error_message
                    )

                    print(
                        f"[LLMManager] "
                        f"{error_message}"
                    )

                    print(
                        f"[LLMManager] "
                        f"No retry for "
                        f"{provider_name}. "
                        f"Moving to fallback."
                    )


                    # Important:
                    # immediately leave retry loop
                    break


                # =================================================
                # NON-RETRYABLE ERROR
                # INVALID REQUEST
                # =================================================

                except ProviderInvalidRequestError as exc:

                    error_message = (
                        f"{provider_name} "
                        f"invalid request: "
                        f"{exc}"
                    )

                    errors.append(
                        error_message
                    )

                    print(
                        f"[LLMManager] "
                        f"{error_message}"
                    )

                    print(
                        f"[LLMManager] "
                        f"No retry for "
                        f"{provider_name}. "
                        f"Moving to fallback."
                    )


                    # Immediately leave retry loop
                    break


                # =================================================
                # UNKNOWN ERROR
                # DO NOT BLINDLY RETRY
                # =================================================

                except Exception as exc:

                    error_message = (
                        f"{provider_name} "
                        f"unexpected failure: "
                        f"{type(exc).__name__}: "
                        f"{exc}"
                    )

                    errors.append(
                        error_message
                    )

                    print(
                        f"[LLMManager] "
                        f"{error_message}"
                    )

                    print(
                        f"[LLMManager] "
                        f"Unknown error. "
                        f"No blind retry. "
                        f"Moving to fallback."
                    )


                    # Unknown exception:
                    # do not repeatedly call API
                    break


            # =================================================
            # CURRENT PROVIDER FAILED
            # MOVE TO FALLBACK
            # =================================================

            print(
                f"[LLMManager] "
                f"{provider_name} could not "
                f"complete the request. "
                f"Trying next provider."
            )


        # =====================================================
        # ALL PROVIDERS FAILED
        # =====================================================

        error_summary = " | ".join(
            errors
        )

        raise RuntimeError(
            "All LLM providers failed. "
            f"Details: {error_summary}"
        )


    # =====================================================
    # EXPONENTIAL BACKOFF
    # =====================================================

    def _wait_before_retry(
        self,
        provider_name: str,
        attempt: int
    ) -> None:

        # Example with retry_delay=1:
        #
        # Failure after attempt 1
        # -> wait 1 second
        #
        # Failure after attempt 2
        # -> wait 2 seconds
        #
        # Failure after attempt 3
        # -> wait 4 seconds

        delay = (
            self.retry_delay
            * (2 ** (attempt - 1))
        )

        print(
            f"[LLMManager] "
            f"Waiting {delay:.1f}s "
            f"before retrying "
            f"{provider_name}..."
        )

        time.sleep(delay)