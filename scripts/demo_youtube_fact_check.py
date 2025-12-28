"""
Demo script to verify checking a YouTube video against documentation.
"""

import os
import asyncio
from dotenv import load_dotenv

from agents.research_agent import research_agent, ResearchAgentDependencies
from config.settings import settings

# Load environment variables
load_dotenv()

async def main():
    # Example: PydanticAI video (if available) vs PydanticAI docs
    # Since I don't have a real PydanticAI video URL handy that I know works with transcripts,
    # I'll use a known tech video URL.
    # Let's use a Python video: "Python 3.12 Release" or similar.
    # Or better, just a generic one.

    # Using a Pydantic video from the search results earlier:
    # "Build An AI Agent WIth PydanticAI" - https://www.youtube.com/watch?v=H63RbTuHTy0
    video_url = "https://www.youtube.com/watch?v=H63RbTuHTy0"

    print(f"Running demo with video: {video_url}")
    print("Goal: Check if the video's claims about PydanticAI align with the official docs.")

    deps = ResearchAgentDependencies(
        brave_api_key=settings.brave_api_key,
        gmail_credentials_path=settings.gmail_credentials_path,
        gmail_token_path=settings.gmail_token_path
    )

    prompt = f"""
    I watched this video: {video_url}

    Please:
    1. Get the transcript of the video.
    2. Summarize what it says about "PydanticAI".
    3. Find the official PydanticAI documentation home page or "Introduction" page using search.
    4. Fetch the content of that page.
    5. Verify if the video's main claims are supported by the documentation.
    """

    try:
        result = await research_agent.run(prompt, deps=deps)
        print("\nResult:")
        print(result.data)
    except Exception as e:
        print(f"Error running agent: {e}")

if __name__ == "__main__":
    asyncio.run(main())
