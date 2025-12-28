"""Tool functions for YouTube transcript fetching and codebase analysis."""

import asyncio
import logging
import re
import os
from typing import List, Dict, Any, Optional
from pathlib import Path

from .models import (
    VideoInfo,
    TranscriptSegment,
    VideoTranscript,
    AIInsight,
    ActionItem,
    ContentBreakdown,
    CodeImprovement,
    DifficultyLevel,
    PriorityLevel
)

logger = logging.getLogger(__name__)


def extract_video_id(url_or_id: str) -> str:
    """
    Extract YouTube video ID from URL or return ID directly.

    Supports formats:
    - https://www.youtube.com/watch?v=VIDEO_ID
    - https://youtu.be/VIDEO_ID
    - https://www.youtube.com/embed/VIDEO_ID
    - VIDEO_ID (direct ID)

    Args:
        url_or_id: YouTube URL or video ID

    Returns:
        Video ID string

    Raises:
        ValueError: If ID cannot be extracted
    """
    if not url_or_id:
        raise ValueError("URL or video ID cannot be empty")

    url_or_id = url_or_id.strip()

    # Check if it's already a video ID (11 characters, alphanumeric with - and _)
    if re.match(r'^[a-zA-Z0-9_-]{11}$', url_or_id):
        return url_or_id

    # Try to extract from various URL formats
    patterns = [
        r'(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/embed/)([a-zA-Z0-9_-]{11})',
        r'youtube\.com/watch\?.*v=([a-zA-Z0-9_-]{11})',
    ]

    for pattern in patterns:
        match = re.search(pattern, url_or_id)
        if match:
            return match.group(1)

    raise ValueError(f"Could not extract video ID from: {url_or_id}")


async def fetch_transcript(video_id: str, languages: List[str] = None) -> VideoTranscript:
    """
    Fetch transcript for a YouTube video.

    Args:
        video_id: YouTube video ID
        languages: Preferred languages (default: ['en'])

    Returns:
        VideoTranscript with segments and full text

    Raises:
        ValueError: If transcript cannot be fetched
    """
    if languages is None:
        languages = ['en']

    try:
        from youtube_transcript_api import YouTubeTranscriptApi

        ytt_api = YouTubeTranscriptApi()

        # Try to fetch transcript
        try:
            transcript_data = ytt_api.fetch(video_id, languages=languages)
            is_auto_generated = False
        except Exception:
            # Try to get auto-generated transcript
            try:
                transcript_list = ytt_api.list(video_id)
                # Find first available transcript
                transcript = transcript_list.find_transcript(languages)
                transcript_data = transcript.fetch()
                is_auto_generated = transcript.is_generated
            except Exception as e:
                raise ValueError(f"Could not fetch transcript: {e}")

        # Convert to our model format
        segments = []
        full_text_parts = []

        for item in transcript_data:
            segment = TranscriptSegment(
                text=item.text,
                start=item.start,
                duration=item.duration
            )
            segments.append(segment)
            full_text_parts.append(item.text)

        video_info = VideoInfo(
            video_id=video_id,
            url=f"https://www.youtube.com/watch?v={video_id}"
        )

        return VideoTranscript(
            video_info=video_info,
            segments=segments,
            full_text=" ".join(full_text_parts),
            language=languages[0] if languages else "en",
            is_auto_generated=is_auto_generated
        )

    except ImportError:
        raise ValueError(
            "youtube-transcript-api is not installed. "
            "Install it with: pip install youtube-transcript-api"
        )
    except Exception as e:
        logger.error(f"Failed to fetch transcript for {video_id}: {e}")
        raise ValueError(f"Failed to fetch transcript: {e}")


async def fetch_multiple_transcripts(
    video_ids: List[str],
    languages: List[str] = None
) -> List[VideoTranscript]:
    """
    Fetch transcripts for multiple videos concurrently.

    Args:
        video_ids: List of YouTube video IDs
        languages: Preferred languages

    Returns:
        List of VideoTranscript objects (skips failed fetches)
    """
    results = []

    for video_id in video_ids:
        try:
            transcript = await fetch_transcript(video_id, languages)
            results.append(transcript)
        except Exception as e:
            logger.warning(f"Skipping video {video_id}: {e}")
            continue

    return results


def analyze_codebase_structure(codebase_path: str) -> Dict[str, Any]:
    """
    Analyze the structure of a codebase.

    Args:
        codebase_path: Path to the codebase root

    Returns:
        Dictionary with codebase structure analysis
    """
    path = Path(codebase_path)

    if not path.exists():
        raise ValueError(f"Codebase path does not exist: {codebase_path}")

    structure = {
        "root": str(path.absolute()),
        "python_files": [],
        "config_files": [],
        "test_files": [],
        "directories": [],
        "total_files": 0,
        "total_lines": 0,
        "patterns_found": []
    }

    # File patterns to look for
    python_extensions = {'.py'}
    config_patterns = {'pyproject.toml', 'setup.py', 'requirements.txt', '.env', 'config.py', 'settings.py'}
    test_patterns = {'test_', '_test.py', 'tests/'}

    # Skip these directories
    skip_dirs = {'.git', '__pycache__', 'node_modules', '.venv', 'venv', '.tox', '.pytest_cache'}

    for root, dirs, files in os.walk(path):
        # Skip unwanted directories
        dirs[:] = [d for d in dirs if d not in skip_dirs]

        rel_root = os.path.relpath(root, path)
        if rel_root != '.':
            structure["directories"].append(rel_root)

        for file in files:
            file_path = os.path.join(root, file)
            rel_path = os.path.relpath(file_path, path)

            structure["total_files"] += 1

            # Categorize files
            if file.endswith('.py'):
                structure["python_files"].append(rel_path)

                # Count lines
                try:
                    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                        structure["total_lines"] += len(f.readlines())
                except Exception:
                    pass

                # Check for test files
                if any(pattern in rel_path for pattern in test_patterns):
                    structure["test_files"].append(rel_path)

            if file in config_patterns:
                structure["config_files"].append(rel_path)

    return structure


def find_code_patterns(
    codebase_path: str,
    patterns_to_find: List[str] = None
) -> Dict[str, List[Dict[str, Any]]]:
    """
    Find specific code patterns in a codebase.

    Args:
        codebase_path: Path to the codebase root
        patterns_to_find: List of pattern names to search for

    Returns:
        Dictionary mapping pattern names to found occurrences
    """
    if patterns_to_find is None:
        patterns_to_find = [
            "async_functions",
            "class_definitions",
            "decorators",
            "imports",
            "error_handling",
            "type_hints"
        ]

    path = Path(codebase_path)
    results = {pattern: [] for pattern in patterns_to_find}

    # Pattern regex mappings
    pattern_regexes = {
        "async_functions": r'async\s+def\s+(\w+)',
        "class_definitions": r'class\s+(\w+)(?:\([^)]*\))?:',
        "decorators": r'@(\w+(?:\.\w+)*(?:\([^)]*\))?)',
        "imports": r'^(?:from\s+[\w.]+\s+)?import\s+.+$',
        "error_handling": r'(?:try:|except\s+\w+|raise\s+\w+)',
        "type_hints": r'def\s+\w+\([^)]*:\s*\w+[^)]*\)\s*(?:->|:)',
    }

    skip_dirs = {'.git', '__pycache__', 'node_modules', '.venv', 'venv'}

    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in skip_dirs]

        for file in files:
            if not file.endswith('.py'):
                continue

            file_path = os.path.join(root, file)
            rel_path = os.path.relpath(file_path, path)

            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    lines = content.split('\n')

                    for pattern_name in patterns_to_find:
                        if pattern_name not in pattern_regexes:
                            continue

                        regex = pattern_regexes[pattern_name]

                        for i, line in enumerate(lines, 1):
                            matches = re.findall(regex, line, re.MULTILINE)
                            if matches:
                                results[pattern_name].append({
                                    "file": rel_path,
                                    "line": i,
                                    "content": line.strip(),
                                    "matches": matches if isinstance(matches[0], str) else [m[0] for m in matches]
                                })
            except Exception as e:
                logger.warning(f"Could not analyze {file_path}: {e}")

    return results


def read_file_content(file_path: str, max_lines: int = 500) -> str:
    """
    Read content from a file with line limit.

    Args:
        file_path: Path to the file
        max_lines: Maximum lines to read

    Returns:
        File content as string
    """
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            lines = f.readlines()[:max_lines]
            return ''.join(lines)
    except Exception as e:
        raise ValueError(f"Could not read file {file_path}: {e}")


def extract_ai_topics_from_text(text: str) -> List[str]:
    """
    Extract AI-related topics from text content.

    Args:
        text: Text content to analyze

    Returns:
        List of AI topics found
    """
    # Common AI/ML topics and their variations
    ai_topics = {
        "llm": ["llm", "large language model", "language model", "gpt", "claude", "gemini"],
        "rag": ["rag", "retrieval augmented", "retrieval-augmented", "vector search"],
        "agents": ["ai agent", "autonomous agent", "agent framework", "pydantic ai", "langchain", "crewai"],
        "embeddings": ["embedding", "vector embedding", "semantic search", "similarity"],
        "fine_tuning": ["fine-tuning", "fine tuning", "finetuning", "lora", "qlora", "peft"],
        "prompt_engineering": ["prompt engineering", "prompt template", "system prompt", "few-shot"],
        "context_window": ["context window", "context length", "token limit", "context size"],
        "transformers": ["transformer", "attention mechanism", "self-attention"],
        "multimodal": ["multimodal", "vision language", "image to text", "audio to text"],
        "tool_use": ["function calling", "tool use", "tool calling", "mcp", "api integration"],
        "memory": ["memory", "conversation history", "context management", "message history"],
        "streaming": ["streaming", "stream response", "real-time", "token by token"],
        "evaluation": ["evaluation", "benchmark", "metrics", "accuracy", "hallucination"],
        "safety": ["guardrails", "safety", "alignment", "content filter", "moderation"],
        "deployment": ["deployment", "inference", "production", "scaling", "api"],
    }

    text_lower = text.lower()
    found_topics = []

    for topic, keywords in ai_topics.items():
        if any(keyword in text_lower for keyword in keywords):
            found_topics.append(topic)

    return found_topics


def suggest_improvements_from_insights(
    insights: List[AIInsight],
    code_patterns: Dict[str, List[Dict[str, Any]]],
    codebase_path: str
) -> List[CodeImprovement]:
    """
    Generate improvement suggestions based on AI insights and code patterns.

    Args:
        insights: List of AI insights from videos
        code_patterns: Code patterns found in codebase
        codebase_path: Path to the codebase

    Returns:
        List of suggested code improvements
    """
    improvements = []

    # Map insights to potential improvements
    for insight in insights:
        techniques = [t.lower() for t in insight.techniques]
        tools = [t.lower() for t in insight.tools_mentioned]

        # Check for async improvements
        if "async" in techniques or "asyncio" in techniques:
            sync_functions = [
                p for p in code_patterns.get("async_functions", [])
                if "async" not in p.get("content", "").lower()
            ]
            # Look for synchronous patterns that could be async
            for pattern in code_patterns.get("imports", [])[:5]:
                if "requests" in pattern.get("content", "").lower():
                    improvements.append(CodeImprovement(
                        file_path=pattern["file"],
                        current_pattern="Using synchronous 'requests' library",
                        suggested_pattern="Consider using 'httpx' with async support",
                        explanation="Async HTTP calls can improve performance in I/O-bound operations",
                        source_insight=insight.topic,
                        priority=PriorityLevel.MEDIUM,
                        implementation_notes="Replace 'import requests' with 'import httpx' and use async client"
                    ))

        # Check for streaming improvements
        if "streaming" in techniques:
            for pattern in code_patterns.get("async_functions", [])[:5]:
                if "run" in pattern.get("content", "").lower() and "stream" not in pattern.get("content", "").lower():
                    improvements.append(CodeImprovement(
                        file_path=pattern["file"],
                        current_pattern=pattern.get("content", ""),
                        suggested_pattern="Consider using .iter() or streaming responses",
                        explanation="Streaming can provide better UX for long-running LLM operations",
                        source_insight=insight.topic,
                        priority=PriorityLevel.LOW,
                        implementation_notes="Use agent.iter() for streaming token output"
                    ))

        # Check for error handling improvements
        if "error handling" in techniques or "retry" in techniques:
            for pattern in code_patterns.get("error_handling", [])[:3]:
                if "except Exception" in pattern.get("content", "") and "retry" not in pattern.get("content", "").lower():
                    improvements.append(CodeImprovement(
                        file_path=pattern["file"],
                        current_pattern=pattern.get("content", ""),
                        suggested_pattern="Add retry logic with exponential backoff",
                        explanation="Retry mechanisms improve reliability for external API calls",
                        source_insight=insight.topic,
                        priority=PriorityLevel.MEDIUM,
                        implementation_notes="Consider using tenacity or implement custom retry decorator"
                    ))

        # Check for type hints
        if "type hints" in techniques or "pydantic" in tools:
            untyped = [
                p for p in code_patterns.get("async_functions", [])
                if "->" not in p.get("content", "")
            ][:3]
            for pattern in untyped:
                improvements.append(CodeImprovement(
                    file_path=pattern["file"],
                    current_pattern=pattern.get("content", ""),
                    suggested_pattern="Add return type hints and parameter type annotations",
                    explanation="Type hints improve code clarity and enable better IDE support",
                    source_insight=insight.topic,
                    priority=PriorityLevel.LOW,
                    implementation_notes="Add -> ReturnType to function signatures"
                ))

    return improvements


def format_breakdown_as_markdown(breakdown: ContentBreakdown) -> str:
    """
    Format content breakdown as readable markdown.

    Args:
        breakdown: ContentBreakdown object

    Returns:
        Formatted markdown string
    """
    lines = []

    # Header
    lines.append(f"# Video Analysis: {breakdown.video_info.title or breakdown.video_info.video_id}")
    lines.append(f"\n**URL:** {breakdown.video_info.url}")
    if breakdown.video_info.channel:
        lines.append(f"**Channel:** {breakdown.video_info.channel}")
    lines.append("")

    # Executive Summary
    lines.append("## Executive Summary")
    lines.append(breakdown.executive_summary)
    lines.append("")

    # Main Topics
    if breakdown.main_topics:
        lines.append("## Main Topics")
        for topic in breakdown.main_topics:
            lines.append(f"- {topic}")
        lines.append("")

    # Key Takeaways
    if breakdown.key_takeaways:
        lines.append("## Key Takeaways")
        for takeaway in breakdown.key_takeaways:
            lines.append(f"- {takeaway}")
        lines.append("")

    # AI Insights
    if breakdown.insights:
        lines.append("## AI Insights")
        for i, insight in enumerate(breakdown.insights, 1):
            lines.append(f"\n### {i}. {insight.topic}")
            lines.append(f"\n{insight.summary}")
            if insight.key_points:
                lines.append("\n**Key Points:**")
                for point in insight.key_points:
                    lines.append(f"- {point}")
            if insight.techniques:
                lines.append(f"\n**Techniques:** {', '.join(insight.techniques)}")
            if insight.tools_mentioned:
                lines.append(f"**Tools:** {', '.join(insight.tools_mentioned)}")
            lines.append(f"**Difficulty:** {insight.difficulty.value}")
        lines.append("")

    # Action Items
    if breakdown.action_items:
        lines.append("## Action Items")
        for i, action in enumerate(breakdown.action_items, 1):
            lines.append(f"\n### {i}. {action.title} ({action.priority.value.upper()} priority)")
            lines.append(f"\n{action.description}")
            if action.steps:
                lines.append("\n**Steps:**")
                for j, step in enumerate(action.steps, 1):
                    lines.append(f"{j}. {step}")
            if action.estimated_effort:
                lines.append(f"\n**Estimated Effort:** {action.estimated_effort}")
            if action.prerequisites:
                lines.append(f"**Prerequisites:** {', '.join(action.prerequisites)}")
        lines.append("")

    # Related Concepts
    if breakdown.related_concepts:
        lines.append("## Related Concepts to Explore")
        for concept in breakdown.related_concepts:
            lines.append(f"- {concept}")
        lines.append("")

    # Glossary
    if breakdown.glossary:
        lines.append("## Glossary")
        for term, definition in breakdown.glossary.items():
            lines.append(f"- **{term}**: {definition}")
        lines.append("")

    return "\n".join(lines)


def format_improvements_as_markdown(improvements: List[CodeImprovement]) -> str:
    """
    Format code improvements as readable markdown.

    Args:
        improvements: List of CodeImprovement objects

    Returns:
        Formatted markdown string
    """
    if not improvements:
        return "No improvements suggested."

    lines = ["# Code Improvement Suggestions", ""]

    # Group by priority
    by_priority = {}
    for imp in improvements:
        priority = imp.priority.value
        if priority not in by_priority:
            by_priority[priority] = []
        by_priority[priority].append(imp)

    priority_order = ["critical", "high", "medium", "low"]

    for priority in priority_order:
        if priority not in by_priority:
            continue

        lines.append(f"## {priority.upper()} Priority")
        lines.append("")

        for i, imp in enumerate(by_priority[priority], 1):
            lines.append(f"### {i}. {imp.file_path}")
            lines.append(f"\n**Current Pattern:**")
            lines.append(f"```\n{imp.current_pattern}\n```")
            lines.append(f"\n**Suggested Change:**")
            lines.append(f"```\n{imp.suggested_pattern}\n```")
            lines.append(f"\n**Why:** {imp.explanation}")
            lines.append(f"\n**Source:** Learned from '{imp.source_insight}'")
            if imp.implementation_notes:
                lines.append(f"\n**Implementation Notes:** {imp.implementation_notes}")
            lines.append("")

    return "\n".join(lines)
