"""Tests for the YouTube AI Agent."""

import pytest
from unittest.mock import Mock, patch, AsyncMock
from pathlib import Path

from youtube_agent.models import (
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
from youtube_agent.tools import (
    extract_video_id,
    analyze_codebase_structure,
    find_code_patterns,
    extract_ai_topics_from_text,
    format_breakdown_as_markdown,
    format_improvements_as_markdown
)


class TestExtractVideoId:
    """Tests for video ID extraction."""

    def test_extract_from_standard_url(self):
        """Test extracting ID from standard YouTube URL."""
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
        assert extract_video_id(url) == "dQw4w9WgXcQ"

    def test_extract_from_short_url(self):
        """Test extracting ID from youtu.be URL."""
        url = "https://youtu.be/dQw4w9WgXcQ"
        assert extract_video_id(url) == "dQw4w9WgXcQ"

    def test_extract_from_embed_url(self):
        """Test extracting ID from embed URL."""
        url = "https://www.youtube.com/embed/dQw4w9WgXcQ"
        assert extract_video_id(url) == "dQw4w9WgXcQ"

    def test_extract_direct_id(self):
        """Test that direct video ID is returned."""
        video_id = "dQw4w9WgXcQ"
        assert extract_video_id(video_id) == video_id

    def test_extract_with_extra_params(self):
        """Test extracting ID from URL with extra parameters."""
        url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ&t=120"
        assert extract_video_id(url) == "dQw4w9WgXcQ"

    def test_invalid_url_raises(self):
        """Test that invalid URL raises ValueError."""
        with pytest.raises(ValueError):
            extract_video_id("https://example.com/video")

    def test_empty_url_raises(self):
        """Test that empty URL raises ValueError."""
        with pytest.raises(ValueError):
            extract_video_id("")


class TestExtractAiTopics:
    """Tests for AI topic extraction."""

    def test_extract_llm_topics(self):
        """Test extracting LLM-related topics."""
        text = "This video covers GPT-4 and large language models for AI applications."
        topics = extract_ai_topics_from_text(text)
        assert "llm" in topics

    def test_extract_rag_topics(self):
        """Test extracting RAG-related topics."""
        text = "We'll implement retrieval augmented generation with vector search."
        topics = extract_ai_topics_from_text(text)
        assert "rag" in topics

    def test_extract_agent_topics(self):
        """Test extracting agent-related topics."""
        text = "Building autonomous AI agents with LangChain and PydanticAI."
        topics = extract_ai_topics_from_text(text)
        assert "agents" in topics

    def test_extract_multiple_topics(self):
        """Test extracting multiple topics."""
        text = """
        Today we'll cover prompt engineering techniques for GPT models,
        implementing RAG with embeddings, and fine-tuning with LoRA.
        """
        topics = extract_ai_topics_from_text(text)
        assert "llm" in topics
        assert "prompt_engineering" in topics
        assert "rag" in topics
        assert "fine_tuning" in topics
        assert "embeddings" in topics

    def test_no_topics_found(self):
        """Test when no AI topics are found."""
        text = "This is a video about cooking pasta."
        topics = extract_ai_topics_from_text(text)
        assert len(topics) == 0


class TestModels:
    """Tests for Pydantic models."""

    def test_video_info_creation(self):
        """Test VideoInfo model creation."""
        info = VideoInfo(
            video_id="abc123def45",
            title="Test Video",
            channel="Test Channel",
            url="https://www.youtube.com/watch?v=abc123def45"
        )
        assert info.video_id == "abc123def45"
        assert info.title == "Test Video"

    def test_transcript_segment_creation(self):
        """Test TranscriptSegment model creation."""
        segment = TranscriptSegment(
            text="Hello world",
            start=0.0,
            duration=2.5
        )
        assert segment.text == "Hello world"
        assert segment.start == 0.0
        assert segment.duration == 2.5

    def test_ai_insight_creation(self):
        """Test AIInsight model creation."""
        insight = AIInsight(
            topic="RAG Implementation",
            summary="How to implement RAG with vector databases",
            key_points=["Use embeddings", "Choose right chunk size"],
            techniques=["semantic search", "reranking"],
            tools_mentioned=["Pinecone", "LangChain"],
            difficulty=DifficultyLevel.INTERMEDIATE
        )
        assert insight.topic == "RAG Implementation"
        assert len(insight.key_points) == 2
        assert insight.difficulty == DifficultyLevel.INTERMEDIATE

    def test_action_item_creation(self):
        """Test ActionItem model creation."""
        action = ActionItem(
            title="Add vector search",
            description="Implement semantic search for documents",
            steps=["Install dependencies", "Create embeddings", "Index documents"],
            priority=PriorityLevel.HIGH,
            estimated_effort="2-3 hours"
        )
        assert action.title == "Add vector search"
        assert action.priority == PriorityLevel.HIGH
        assert len(action.steps) == 3

    def test_code_improvement_creation(self):
        """Test CodeImprovement model creation."""
        improvement = CodeImprovement(
            file_path="agents/research_agent.py",
            current_pattern="def sync_function():",
            suggested_pattern="async def async_function():",
            explanation="Async improves performance for I/O operations",
            source_insight="Async patterns video",
            priority=PriorityLevel.MEDIUM
        )
        assert improvement.file_path == "agents/research_agent.py"
        assert improvement.priority == PriorityLevel.MEDIUM


class TestFormatting:
    """Tests for markdown formatting functions."""

    def test_format_breakdown_as_markdown(self):
        """Test formatting content breakdown as markdown."""
        video_info = VideoInfo(
            video_id="test123",
            title="Test Video",
            channel="AI Channel",
            url="https://youtube.com/watch?v=test123"
        )

        insight = AIInsight(
            topic="Test Topic",
            summary="Test summary",
            key_points=["Point 1", "Point 2"],
            techniques=["technique1"],
            tools_mentioned=["tool1"],
            difficulty=DifficultyLevel.BEGINNER
        )

        action = ActionItem(
            title="Test Action",
            description="Test description",
            steps=["Step 1", "Step 2"],
            priority=PriorityLevel.HIGH,
            estimated_effort="1 hour"
        )

        breakdown = ContentBreakdown(
            video_info=video_info,
            executive_summary="This is a test summary",
            main_topics=["Topic 1", "Topic 2"],
            insights=[insight],
            action_items=[action],
            key_takeaways=["Takeaway 1"]
        )

        markdown = format_breakdown_as_markdown(breakdown)

        assert "# Video Analysis: Test Video" in markdown
        assert "## Executive Summary" in markdown
        assert "## Main Topics" in markdown
        assert "## Key Takeaways" in markdown
        assert "## AI Insights" in markdown
        assert "## Action Items" in markdown
        assert "Test Topic" in markdown
        assert "Test Action" in markdown

    def test_format_improvements_as_markdown(self):
        """Test formatting improvements as markdown."""
        improvements = [
            CodeImprovement(
                file_path="test.py",
                current_pattern="old code",
                suggested_pattern="new code",
                explanation="This is better",
                source_insight="Video 1",
                priority=PriorityLevel.HIGH
            ),
            CodeImprovement(
                file_path="test2.py",
                current_pattern="old code 2",
                suggested_pattern="new code 2",
                explanation="This is also better",
                source_insight="Video 2",
                priority=PriorityLevel.LOW
            )
        ]

        markdown = format_improvements_as_markdown(improvements)

        assert "# Code Improvement Suggestions" in markdown
        assert "## HIGH Priority" in markdown
        assert "## LOW Priority" in markdown
        assert "test.py" in markdown
        assert "test2.py" in markdown

    def test_format_empty_improvements(self):
        """Test formatting empty improvements list."""
        markdown = format_improvements_as_markdown([])
        assert "No improvements suggested" in markdown


class TestCodebaseAnalysis:
    """Tests for codebase analysis functions."""

    def test_analyze_codebase_structure(self, tmp_path):
        """Test analyzing codebase structure."""
        # Create test structure
        (tmp_path / "src").mkdir()
        (tmp_path / "tests").mkdir()
        (tmp_path / "src" / "main.py").write_text("print('hello')")
        (tmp_path / "tests" / "test_main.py").write_text("def test_main(): pass")
        (tmp_path / "requirements.txt").write_text("pydantic>=2.0.0")

        structure = analyze_codebase_structure(str(tmp_path))

        assert structure["total_files"] >= 3
        assert len(structure["python_files"]) >= 2
        assert len(structure["config_files"]) >= 1
        assert len(structure["test_files"]) >= 1

    def test_analyze_nonexistent_path_raises(self):
        """Test that nonexistent path raises ValueError."""
        with pytest.raises(ValueError):
            analyze_codebase_structure("/nonexistent/path")

    def test_find_code_patterns(self, tmp_path):
        """Test finding code patterns."""
        # Create test file with patterns
        test_file = tmp_path / "test_code.py"
        test_file.write_text("""
import asyncio
from typing import List

class MyClass:
    pass

@decorator
async def my_async_function(x: int) -> str:
    try:
        return str(x)
    except ValueError:
        raise RuntimeError("Error")
""")

        patterns = find_code_patterns(str(tmp_path))

        assert len(patterns["async_functions"]) >= 1
        assert len(patterns["class_definitions"]) >= 1
        assert len(patterns["decorators"]) >= 1
        assert len(patterns["imports"]) >= 1
        assert len(patterns["error_handling"]) >= 1


class TestYouTubeAgentIntegration:
    """Integration tests for the YouTube agent (using mocks)."""

    @pytest.mark.asyncio
    async def test_agent_with_test_model(self):
        """Test agent with TestModel."""
        from pydantic_ai.models.test import TestModel
        from youtube_agent.agent import youtube_agent, YouTubeAgentDependencies

        test_model = TestModel()
        deps = YouTubeAgentDependencies(codebase_path=None)

        with youtube_agent.override(model=test_model):
            result = await youtube_agent.run(
                "What AI topics can you help me learn about?",
                deps=deps
            )

            # TestModel returns empty string by default
            assert result is not None

    @pytest.mark.asyncio
    async def test_transcript_fetch_tool_mock(self):
        """Test transcript fetching with mocked API."""
        from youtube_agent.tools import fetch_transcript

        with patch("youtube_transcript_api.YouTubeTranscriptApi") as mock_api:
            # Setup mock
            mock_instance = Mock()
            mock_api.return_value = mock_instance

            mock_transcript = [
                Mock(text="Hello world", start=0.0, duration=2.0),
                Mock(text="This is a test", start=2.0, duration=3.0)
            ]
            mock_instance.fetch.return_value = mock_transcript

            # Test
            result = await fetch_transcript("test_video_id")

            assert result.video_info.video_id == "test_video_id"
            assert len(result.segments) == 2
            assert "Hello world" in result.full_text
