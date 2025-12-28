"""
YouTube AI Agent for analyzing video transcripts and suggesting codebase improvements.

This agent:
1. Fetches transcripts from AI-focused YouTube channels
2. Breaks down content into easy-to-learn and actionable items
3. Analyzes your codebase and suggests improvements based on learned techniques
"""

import logging
from typing import Dict, Any, List, Optional
from dataclasses import dataclass

from pydantic_ai import Agent, RunContext

from config.providers import get_llm_model
from .tools import (
    extract_video_id,
    fetch_transcript,
    fetch_multiple_transcripts,
    analyze_codebase_structure,
    find_code_patterns,
    read_file_content,
    extract_ai_topics_from_text,
    suggest_improvements_from_insights,
    format_breakdown_as_markdown,
    format_improvements_as_markdown
)
from .models import (
    VideoTranscript,
    AIInsight,
    ActionItem,
    ContentBreakdown,
    CodeImprovement,
    DifficultyLevel,
    PriorityLevel
)

logger = logging.getLogger(__name__)


SYSTEM_PROMPT = """
You are an expert AI researcher and software engineer who helps users learn from YouTube videos about AI techniques and apply those learnings to improve their codebases.

Your capabilities:
1. **Transcript Analysis**: Fetch and analyze transcripts from YouTube videos about AI, machine learning, and software engineering
2. **Content Breakdown**: Break down complex AI topics into easy-to-understand summaries with actionable takeaways
3. **Codebase Analysis**: Analyze Python codebases to understand their structure and patterns
4. **Improvement Suggestions**: Suggest specific code improvements based on techniques learned from videos

When analyzing video content:
- Extract key AI techniques, tools, and best practices mentioned
- Identify actionable items that can be applied immediately
- Note difficulty levels and prerequisites for each technique
- Highlight tools and libraries mentioned

When suggesting codebase improvements:
- Be specific about which files and patterns to change
- Explain the reasoning behind each suggestion
- Prioritize improvements by impact and effort
- Connect improvements back to the video content that inspired them

Focus on:
- PydanticAI patterns and best practices
- Async/await patterns for AI applications
- Error handling and retry logic
- Type hints and validation
- Streaming and real-time responses
- Tool/function calling patterns
- Memory and context management

Always provide practical, actionable advice that can be implemented immediately.
"""


@dataclass
class YouTubeAgentDependencies:
    """Dependencies for the YouTube AI agent."""
    codebase_path: Optional[str] = None
    session_id: Optional[str] = None


# Initialize the YouTube AI agent
youtube_agent = Agent(
    get_llm_model(),
    deps_type=YouTubeAgentDependencies,
    system_prompt=SYSTEM_PROMPT
)


@youtube_agent.tool
async def get_video_transcript(
    ctx: RunContext[YouTubeAgentDependencies],
    video_url: str,
    language: str = "en"
) -> Dict[str, Any]:
    """
    Fetch the transcript of a YouTube video.

    Args:
        video_url: YouTube video URL or video ID
        language: Preferred transcript language (default: 'en')

    Returns:
        Dictionary with video info and full transcript text
    """
    try:
        video_id = extract_video_id(video_url)
        logger.info(f"Fetching transcript for video: {video_id}")

        transcript = await fetch_transcript(video_id, languages=[language])

        return {
            "success": True,
            "video_id": transcript.video_info.video_id,
            "url": transcript.video_info.url,
            "transcript": transcript.full_text,
            "segment_count": len(transcript.segments),
            "is_auto_generated": transcript.is_auto_generated,
            "language": transcript.language
        }

    except Exception as e:
        logger.error(f"Failed to fetch transcript: {e}")
        return {
            "success": False,
            "error": str(e),
            "video_url": video_url
        }


@youtube_agent.tool
async def analyze_transcript_content(
    ctx: RunContext[YouTubeAgentDependencies],
    transcript_text: str,
    video_title: Optional[str] = None
) -> Dict[str, Any]:
    """
    Analyze video transcript to extract AI insights and actionable items.

    The agent will process the transcript and identify:
    - Main AI topics and techniques discussed
    - Key takeaways and learnings
    - Actionable items that can be applied
    - Tools and libraries mentioned

    Args:
        transcript_text: Full transcript text to analyze
        video_title: Optional video title for context

    Returns:
        Dictionary with extracted topics and preliminary analysis
    """
    try:
        # Extract AI topics from the text
        topics = extract_ai_topics_from_text(transcript_text)

        # Get word count for context
        word_count = len(transcript_text.split())

        return {
            "success": True,
            "title": video_title or "Unknown Video",
            "word_count": word_count,
            "ai_topics_detected": topics,
            "topic_count": len(topics),
            "transcript_preview": transcript_text[:1000] + "..." if len(transcript_text) > 1000 else transcript_text,
            "analysis_note": "Use this information to create a detailed content breakdown with insights and action items."
        }

    except Exception as e:
        logger.error(f"Failed to analyze transcript: {e}")
        return {
            "success": False,
            "error": str(e)
        }


@youtube_agent.tool
async def scan_codebase(
    ctx: RunContext[YouTubeAgentDependencies],
    codebase_path: Optional[str] = None
) -> Dict[str, Any]:
    """
    Scan and analyze the structure of a codebase.

    Args:
        codebase_path: Path to the codebase root (uses deps path if not provided)

    Returns:
        Dictionary with codebase structure analysis
    """
    try:
        path = codebase_path or ctx.deps.codebase_path

        if not path:
            return {
                "success": False,
                "error": "No codebase path provided. Please specify a path."
            }

        logger.info(f"Scanning codebase at: {path}")
        structure = analyze_codebase_structure(path)

        return {
            "success": True,
            "codebase_root": structure["root"],
            "total_python_files": len(structure["python_files"]),
            "total_test_files": len(structure["test_files"]),
            "total_lines": structure["total_lines"],
            "config_files": structure["config_files"],
            "directories": structure["directories"][:20],  # Limit output
            "python_files_sample": structure["python_files"][:20]  # Sample
        }

    except Exception as e:
        logger.error(f"Failed to scan codebase: {e}")
        return {
            "success": False,
            "error": str(e)
        }


@youtube_agent.tool
async def find_patterns_in_code(
    ctx: RunContext[YouTubeAgentDependencies],
    codebase_path: Optional[str] = None,
    patterns: Optional[List[str]] = None
) -> Dict[str, Any]:
    """
    Find specific code patterns in the codebase.

    Args:
        codebase_path: Path to the codebase (uses deps path if not provided)
        patterns: List of patterns to find (async_functions, class_definitions, decorators, imports, error_handling, type_hints)

    Returns:
        Dictionary with found patterns by category
    """
    try:
        path = codebase_path or ctx.deps.codebase_path

        if not path:
            return {
                "success": False,
                "error": "No codebase path provided."
            }

        logger.info(f"Finding code patterns in: {path}")
        patterns_found = find_code_patterns(path, patterns)

        # Summarize results
        summary = {}
        for pattern_name, occurrences in patterns_found.items():
            summary[pattern_name] = {
                "count": len(occurrences),
                "samples": occurrences[:5]  # Limit to 5 samples per pattern
            }

        return {
            "success": True,
            "patterns": summary,
            "total_patterns_found": sum(len(v) for v in patterns_found.values())
        }

    except Exception as e:
        logger.error(f"Failed to find patterns: {e}")
        return {
            "success": False,
            "error": str(e)
        }


@youtube_agent.tool
async def read_source_file(
    ctx: RunContext[YouTubeAgentDependencies],
    file_path: str,
    max_lines: int = 200
) -> Dict[str, Any]:
    """
    Read the content of a source file for detailed analysis.

    Args:
        file_path: Path to the file to read
        max_lines: Maximum number of lines to read (default: 200)

    Returns:
        Dictionary with file content
    """
    try:
        content = read_file_content(file_path, max_lines)
        line_count = len(content.split('\n'))

        return {
            "success": True,
            "file_path": file_path,
            "content": content,
            "line_count": line_count,
            "truncated": line_count >= max_lines
        }

    except Exception as e:
        logger.error(f"Failed to read file: {e}")
        return {
            "success": False,
            "error": str(e),
            "file_path": file_path
        }


@youtube_agent.tool_plain
def create_content_breakdown(
    video_id: str,
    video_url: str,
    executive_summary: str,
    main_topics: List[str],
    key_takeaways: List[str],
    insights: List[Dict[str, Any]],
    action_items: List[Dict[str, Any]],
    related_concepts: Optional[List[str]] = None,
    glossary: Optional[Dict[str, str]] = None,
    video_title: Optional[str] = None,
    channel: Optional[str] = None
) -> str:
    """
    Create a structured content breakdown from analyzed video content.

    This tool formats the analysis into a readable markdown document.

    Args:
        video_id: YouTube video ID
        video_url: Full YouTube URL
        executive_summary: Brief summary of the video content
        main_topics: List of main topics covered
        key_takeaways: Key learnings from the video
        insights: List of AI insights (each with topic, summary, key_points, techniques, tools_mentioned, difficulty)
        action_items: List of actionable items (each with title, description, steps, priority, estimated_effort)
        related_concepts: Optional related concepts to explore
        glossary: Optional technical term definitions
        video_title: Optional video title
        channel: Optional channel name

    Returns:
        Formatted markdown breakdown
    """
    from .models import VideoInfo, AIInsight, ActionItem, ContentBreakdown, DifficultyLevel, PriorityLevel

    # Create video info
    video_info = VideoInfo(
        video_id=video_id,
        title=video_title,
        channel=channel,
        url=video_url
    )

    # Convert insights
    parsed_insights = []
    for insight_data in insights:
        difficulty = insight_data.get("difficulty", "intermediate")
        if isinstance(difficulty, str):
            try:
                difficulty = DifficultyLevel(difficulty.lower())
            except ValueError:
                difficulty = DifficultyLevel.INTERMEDIATE

        parsed_insights.append(AIInsight(
            topic=insight_data.get("topic", "Unknown"),
            summary=insight_data.get("summary", ""),
            key_points=insight_data.get("key_points", []),
            techniques=insight_data.get("techniques", []),
            tools_mentioned=insight_data.get("tools_mentioned", []),
            difficulty=difficulty
        ))

    # Convert action items
    parsed_actions = []
    for action_data in action_items:
        priority = action_data.get("priority", "medium")
        if isinstance(priority, str):
            try:
                priority = PriorityLevel(priority.lower())
            except ValueError:
                priority = PriorityLevel.MEDIUM

        parsed_actions.append(ActionItem(
            title=action_data.get("title", "Unknown"),
            description=action_data.get("description", ""),
            steps=action_data.get("steps", []),
            priority=priority,
            estimated_effort=action_data.get("estimated_effort", ""),
            prerequisites=action_data.get("prerequisites", []),
            resources=action_data.get("resources", [])
        ))

    # Create breakdown
    breakdown = ContentBreakdown(
        video_info=video_info,
        executive_summary=executive_summary,
        main_topics=main_topics,
        insights=parsed_insights,
        action_items=parsed_actions,
        key_takeaways=key_takeaways,
        related_concepts=related_concepts or [],
        glossary=glossary or {}
    )

    return format_breakdown_as_markdown(breakdown)


@youtube_agent.tool_plain
def create_improvement_suggestions(
    improvements: List[Dict[str, Any]]
) -> str:
    """
    Format code improvement suggestions as a readable markdown document.

    Args:
        improvements: List of improvement suggestions, each with:
            - file_path: Path to the file
            - current_pattern: Current code pattern
            - suggested_pattern: Suggested improvement
            - explanation: Why this improvement is recommended
            - source_insight: Which video insight inspired this
            - priority: low, medium, high, or critical
            - implementation_notes: Notes for implementation

    Returns:
        Formatted markdown document with improvement suggestions
    """
    parsed_improvements = []

    for imp_data in improvements:
        priority = imp_data.get("priority", "medium")
        if isinstance(priority, str):
            try:
                priority = PriorityLevel(priority.lower())
            except ValueError:
                priority = PriorityLevel.MEDIUM

        parsed_improvements.append(CodeImprovement(
            file_path=imp_data.get("file_path", "unknown"),
            current_pattern=imp_data.get("current_pattern", ""),
            suggested_pattern=imp_data.get("suggested_pattern", ""),
            explanation=imp_data.get("explanation", ""),
            source_insight=imp_data.get("source_insight", "Video analysis"),
            priority=priority,
            implementation_notes=imp_data.get("implementation_notes", "")
        ))

    return format_improvements_as_markdown(parsed_improvements)


@youtube_agent.tool
async def get_multiple_transcripts(
    ctx: RunContext[YouTubeAgentDependencies],
    video_urls: List[str],
    language: str = "en"
) -> Dict[str, Any]:
    """
    Fetch transcripts from multiple YouTube videos.

    Args:
        video_urls: List of YouTube video URLs or IDs
        language: Preferred transcript language (default: 'en')

    Returns:
        Dictionary with transcripts from all successfully fetched videos
    """
    try:
        video_ids = []
        for url in video_urls:
            try:
                video_ids.append(extract_video_id(url))
            except ValueError as e:
                logger.warning(f"Skipping invalid URL: {url} - {e}")

        if not video_ids:
            return {
                "success": False,
                "error": "No valid video URLs provided"
            }

        logger.info(f"Fetching transcripts for {len(video_ids)} videos")
        transcripts = await fetch_multiple_transcripts(video_ids, [language])

        results = []
        for transcript in transcripts:
            results.append({
                "video_id": transcript.video_info.video_id,
                "url": transcript.video_info.url,
                "transcript": transcript.full_text,
                "word_count": len(transcript.full_text.split())
            })

        return {
            "success": True,
            "total_requested": len(video_urls),
            "total_fetched": len(results),
            "transcripts": results
        }

    except Exception as e:
        logger.error(f"Failed to fetch multiple transcripts: {e}")
        return {
            "success": False,
            "error": str(e)
        }
