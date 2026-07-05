class ProviderError(Exception):
    """
    Base exception for all LLM provider-related failures.
    """
    pass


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