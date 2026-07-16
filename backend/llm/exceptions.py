class ProviderError(Exception):
    """
    Base exception for all LLM provider-related failures.
    """
    pass


# =========================================================
# RETRYABLE ERRORS
# These failures may be temporary.
# LLMManager may retry the same provider.
# =========================================================

class ProviderRateLimitError(ProviderError):
    """
    Raised when a provider quota or rate limit is reached.
    """
    pass


class ProviderTimeoutError(ProviderError):
    """
    Raised when a provider request times out.
    """
    pass


class ProviderUnavailableError(ProviderError):
    """
    Raised when a provider is temporarily unavailable.
    """
    pass


# =========================================================
# NON-RETRYABLE ERRORS
# Retrying the same provider usually will not help.
# LLMManager should skip retry and move to fallback.
# =========================================================

class ProviderAuthenticationError(ProviderError):
    """
    Raised when API authentication fails,
    such as an invalid or missing API key.
    """
    pass


class ProviderInvalidRequestError(ProviderError):
    """
    Raised when the provider rejects the request
    because it is invalid or malformed.
    """
    pass