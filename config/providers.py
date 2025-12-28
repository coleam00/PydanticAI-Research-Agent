"""
Flexible provider configuration for LLM models.
"""

from typing import Optional, Union
import os

from pydantic_ai.providers.openai import OpenAIProvider
from pydantic_ai.models.openai import OpenAIModel
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider

from .settings import settings


def get_llm_model(model_choice: Optional[str] = None) -> Union[OpenAIModel, GoogleModel]:
    """
    Get LLM model configuration based on environment variables.
    
    Args:
        model_choice: Optional override for model choice
    
    Returns:
        Configured OpenAI-compatible model or Google model
    """
    provider_name = settings.llm_provider.lower()

    # Check for Google/Gemini provider
    if provider_name == "google":
        model_name = model_choice or settings.llm_model
        # GoogleProvider typically reads GOOGLE_API_KEY from env
        # but we can pass it explicitly if stored in settings
        api_key = os.getenv("GOOGLE_API_KEY") or getattr(settings, "google_api_key", None)

        provider = GoogleProvider(api_key=api_key)
        return GoogleModel(model_name, provider=provider)

    # Default to OpenAI
    llm_choice = model_choice or settings.llm_model
    base_url = settings.llm_base_url
    api_key = settings.llm_api_key
    
    # Create provider based on configuration
    provider = OpenAIProvider(base_url=base_url, api_key=api_key)
    
    return OpenAIModel(llm_choice, provider=provider)


def get_model_info() -> dict:
    """
    Get information about current model configuration.
    
    Returns:
        Dictionary with model configuration info
    """
    return {
        "llm_provider": settings.llm_provider,
        "llm_model": settings.llm_model,
        "llm_base_url": settings.llm_base_url,
        "app_env": settings.app_env,
        "debug": settings.debug,
    }


def validate_llm_configuration() -> bool:
    """
    Validate that LLM configuration is properly set.
    
    Returns:
        True if configuration is valid
    """
    try:
        # Check if we can create a model instance
        get_llm_model()
        return True
    except Exception as e:
        print(f"LLM configuration validation failed: {e}")
        return False
