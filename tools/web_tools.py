"""
Tools for fetching content from web pages.
"""

import logging
import httpx
from typing import Dict, Any

logger = logging.getLogger(__name__)

async def fetch_page_content(url: str) -> Dict[str, Any]:
    """
    Fetches the text content of a web page.

    Args:
        url: The URL of the web page to fetch.

    Returns:
        A dictionary containing the page content or an error message.
    """
    try:
        async with httpx.AsyncClient(follow_redirects=True, timeout=30.0) as client:
            response = await client.get(url)
            response.raise_for_status()

            # Simple text extraction - in a real app, use BeautifulSoup or similar
            # For now, we return the raw HTML or text if it's a text file
            # Ideally, we would strip HTML tags here.

            # Use a very basic stripping for now to avoid huge tokens
            # For production, use beautifulsoup4
            content = response.text

            # Very basic cleanup (optional, better to let LLM handle or use BS4 if installed)
            # We'll just return the full text and let LLM parse it, or limit it if it's too huge.
            # Truncate to 100k chars to avoid blowing up context if it's massive
            truncated = False
            if len(content) > 100000:
                content = content[:100000]
                truncated = True

            return {
                "url": url,
                "content": content,
                "status_code": response.status_code,
                "truncated": truncated,
                "success": True
            }

    except Exception as e:
        logger.error(f"Failed to fetch page {url}: {e}")
        return {
            "url": url,
            "error": str(e),
            "success": False
        }
