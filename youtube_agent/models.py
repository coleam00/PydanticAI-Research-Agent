"""Pydantic models for YouTube AI Agent data structures."""

from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
from enum import Enum


class DifficultyLevel(str, Enum):
    """Difficulty level for learning content."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


class PriorityLevel(str, Enum):
    """Priority level for action items and improvements."""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class VideoInfo(BaseModel):
    """Information about a YouTube video."""
    video_id: str = Field(..., description="YouTube video ID")
    title: Optional[str] = Field(None, description="Video title")
    channel: Optional[str] = Field(None, description="Channel name")
    url: str = Field(..., description="Full YouTube URL")
    duration_seconds: Optional[int] = Field(None, description="Video duration in seconds")


class TranscriptSegment(BaseModel):
    """A segment of video transcript with timing."""
    text: str = Field(..., description="Transcript text")
    start: float = Field(..., description="Start time in seconds")
    duration: float = Field(..., description="Duration in seconds")


class VideoTranscript(BaseModel):
    """Complete video transcript with metadata."""
    video_info: VideoInfo
    segments: List[TranscriptSegment] = Field(default_factory=list)
    full_text: str = Field("", description="Complete transcript as single text")
    language: str = Field("en", description="Transcript language code")
    is_auto_generated: bool = Field(False, description="Whether transcript is auto-generated")


class AIInsight(BaseModel):
    """An insight extracted from AI-focused video content."""
    topic: str = Field(..., description="Main topic of the insight")
    summary: str = Field(..., description="Brief summary of the insight")
    key_points: List[str] = Field(default_factory=list, description="Key takeaways")
    techniques: List[str] = Field(default_factory=list, description="AI techniques mentioned")
    tools_mentioned: List[str] = Field(default_factory=list, description="Tools/libraries mentioned")
    difficulty: DifficultyLevel = Field(DifficultyLevel.INTERMEDIATE, description="Difficulty level")
    timestamp_start: Optional[float] = Field(None, description="Start timestamp in video")


class ActionItem(BaseModel):
    """Actionable item derived from video content."""
    title: str = Field(..., description="Action item title")
    description: str = Field(..., description="Detailed description")
    steps: List[str] = Field(default_factory=list, description="Step-by-step instructions")
    priority: PriorityLevel = Field(PriorityLevel.MEDIUM, description="Priority level")
    estimated_effort: str = Field("", description="Estimated effort (e.g., '1-2 hours')")
    prerequisites: List[str] = Field(default_factory=list, description="Required prerequisites")
    resources: List[str] = Field(default_factory=list, description="Helpful resources/links")


class ContentBreakdown(BaseModel):
    """Structured breakdown of video content for learning."""
    video_info: VideoInfo
    executive_summary: str = Field(..., description="Brief executive summary")
    main_topics: List[str] = Field(default_factory=list, description="Main topics covered")
    insights: List[AIInsight] = Field(default_factory=list, description="AI insights extracted")
    action_items: List[ActionItem] = Field(default_factory=list, description="Actionable items")
    key_takeaways: List[str] = Field(default_factory=list, description="Key takeaways")
    related_concepts: List[str] = Field(default_factory=list, description="Related concepts to explore")
    glossary: dict = Field(default_factory=dict, description="Technical terms explained")


class CodeImprovement(BaseModel):
    """A suggested improvement to apply to a codebase."""
    file_path: str = Field(..., description="Path to the file to improve")
    current_pattern: str = Field(..., description="Current pattern/code found")
    suggested_pattern: str = Field(..., description="Suggested improvement")
    explanation: str = Field(..., description="Why this improvement is recommended")
    source_insight: str = Field(..., description="Which video insight inspired this")
    priority: PriorityLevel = Field(PriorityLevel.MEDIUM, description="Priority level")
    implementation_notes: str = Field("", description="Notes for implementation")


class AnalysisReport(BaseModel):
    """Complete analysis report combining video insights and codebase improvements."""
    generated_at: datetime = Field(default_factory=datetime.now)
    videos_analyzed: List[VideoInfo] = Field(default_factory=list)
    content_breakdown: Optional[ContentBreakdown] = None
    codebase_path: Optional[str] = Field(None, description="Path to analyzed codebase")
    improvements: List[CodeImprovement] = Field(default_factory=list)
    summary: str = Field("", description="Overall summary")
    next_steps: List[str] = Field(default_factory=list, description="Recommended next steps")
