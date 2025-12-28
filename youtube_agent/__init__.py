"""YouTube AI Agent for transcript analysis and codebase improvement suggestions."""

from .agent import youtube_agent, YouTubeAgentDependencies
from .models import (
    VideoInfo,
    TranscriptSegment,
    VideoTranscript,
    AIInsight,
    ActionItem,
    ContentBreakdown,
    CodeImprovement,
    AnalysisReport
)

__all__ = [
    "youtube_agent",
    "YouTubeAgentDependencies",
    "VideoInfo",
    "TranscriptSegment",
    "VideoTranscript",
    "AIInsight",
    "ActionItem",
    "ContentBreakdown",
    "CodeImprovement",
    "AnalysisReport"
]
