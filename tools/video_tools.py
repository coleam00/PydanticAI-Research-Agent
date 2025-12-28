"""
Tools for extracting content from YouTube videos.
"""

import logging
from typing import Dict, Any, Optional
from urllib.parse import urlparse, parse_qs
from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api.formatters import TextFormatter

logger = logging.getLogger(__name__)

def extract_video_id(url: str) -> Optional[str]:
    """
    Extracts the video ID from a YouTube URL.

    Args:
        url: The YouTube URL.

    Returns:
        The video ID if found, otherwise None.
    """
    parsed_url = urlparse(url)

    if parsed_url.hostname == 'youtu.be':
        return parsed_url.path[1:]

    if parsed_url.hostname in ('www.youtube.com', 'youtube.com'):
        if parsed_url.path == '/watch':
            query = parse_qs(parsed_url.query)
            return query.get('v', [None])[0]
        if parsed_url.path.startswith('/embed/'):
            return parsed_url.path.split('/')[2]
        if parsed_url.path.startswith('/v/'):
            return parsed_url.path.split('/')[2]

    return None

async def get_video_transcript(video_url: str) -> Dict[str, Any]:
    """
    Retrieves the transcript of a YouTube video.

    Args:
        video_url: The URL of the YouTube video.

    Returns:
        A dictionary containing the transcript text or an error message.
    """
    video_id = extract_video_id(video_url)
    if not video_id:
        return {"error": "Invalid YouTube URL. Could not extract video ID."}

    try:
        # Get the transcript
        transcript_list = YouTubeTranscriptApi.get_transcript(video_id)

        # Format the transcript as plain text
        formatter = TextFormatter()
        text_formatted = formatter.format_transcript(transcript_list)

        return {
            "video_url": video_url,
            "video_id": video_id,
            "transcript": text_formatted,
            "success": True
        }
    except Exception as e:
        logger.error(f"Failed to get transcript for {video_url}: {e}")
        return {
            "video_url": video_url,
            "video_id": video_id,
            "error": str(e),
            "success": False
        }
