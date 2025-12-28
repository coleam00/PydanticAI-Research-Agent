"""Tests for the FastAPI backend API."""

import pytest
from unittest.mock import patch, AsyncMock, Mock
from fastapi.testclient import TestClient

# Import the FastAPI app
from backend.main import app, transcript_library, TranscriptLibraryItem
from datetime import datetime


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


@pytest.fixture
def sample_transcript():
    """Create a sample transcript for testing."""
    return TranscriptLibraryItem(
        id="test_123",
        video_id="abc123",
        video_url="https://www.youtube.com/watch?v=abc123",
        title="Test Video",
        channel="Test Channel",
        transcript_preview="This is a test transcript preview...",
        word_count=1000,
        ai_topics=["llm", "agents"],
        saved_at=datetime.now(),
        full_transcript="Full transcript content here."
    )


class TestHealthEndpoints:
    """Tests for health check endpoints."""

    def test_root_endpoint(self, client):
        """Test the root endpoint returns status ok."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "ok"
        assert data["service"] == "DevAgent API"

    def test_health_check(self, client):
        """Test the health check endpoint."""
        response = client.get("/api/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data
        assert "library_count" in data


class TestLibraryEndpoints:
    """Tests for library CRUD endpoints."""

    def test_get_empty_library(self, client):
        """Test getting an empty library."""
        # Clear the library
        transcript_library.clear()

        response = client.get("/api/library")
        assert response.status_code == 200
        assert response.json() == []

    def test_get_library_with_items(self, client, sample_transcript):
        """Test getting library with items."""
        transcript_library.clear()
        transcript_library[sample_transcript.id] = sample_transcript

        response = client.get("/api/library")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 1
        assert data[0]["video_id"] == "abc123"

    def test_get_library_item(self, client, sample_transcript):
        """Test getting a specific library item."""
        transcript_library.clear()
        transcript_library[sample_transcript.id] = sample_transcript

        response = client.get(f"/api/library/{sample_transcript.id}")
        assert response.status_code == 200
        data = response.json()
        assert data["video_id"] == "abc123"
        assert data["title"] == "Test Video"

    def test_get_nonexistent_library_item(self, client):
        """Test getting a non-existent library item."""
        response = client.get("/api/library/nonexistent")
        assert response.status_code == 404

    def test_delete_library_item(self, client, sample_transcript):
        """Test deleting a library item."""
        transcript_library.clear()
        transcript_library[sample_transcript.id] = sample_transcript

        response = client.delete(f"/api/library/{sample_transcript.id}")
        assert response.status_code == 200
        assert sample_transcript.id not in transcript_library

    def test_delete_nonexistent_item(self, client):
        """Test deleting a non-existent item."""
        response = client.delete("/api/library/nonexistent")
        assert response.status_code == 404


class TestVideoAnalysisEndpoints:
    """Tests for video analysis endpoints."""

    @patch("backend.main.fetch_transcript")
    @patch("backend.main.extract_video_id")
    def test_analyze_video_success(self, mock_extract, mock_fetch, client):
        """Test successful video analysis."""
        from youtube_agent.models import VideoInfo, VideoTranscript

        mock_extract.return_value = "test_video_id"

        # Create mock transcript
        mock_transcript = Mock()
        mock_transcript.video_info = Mock()
        mock_transcript.video_info.video_id = "test_video_id"
        mock_transcript.video_info.url = "https://youtube.com/watch?v=test_video_id"
        mock_transcript.video_info.title = "Test Video"
        mock_transcript.video_info.channel = "Test Channel"
        mock_transcript.full_text = "This is a test transcript about AI agents and LLMs."

        mock_fetch.return_value = mock_transcript

        transcript_library.clear()

        response = client.post(
            "/api/videos/analyze",
            json={"video_url": "https://youtube.com/watch?v=test_video_id", "save_to_library": True}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["video_id"] == "test_video_id"
        assert "library_id" in data

    def test_analyze_video_invalid_url(self, client):
        """Test analyzing with invalid URL."""
        with patch("backend.main.extract_video_id") as mock_extract:
            mock_extract.side_effect = ValueError("Invalid URL")

            response = client.post(
                "/api/videos/analyze",
                json={"video_url": "invalid_url", "save_to_library": True}
            )

            assert response.status_code == 400


class TestCodebaseEndpoints:
    """Tests for codebase analysis endpoints."""

    @patch("backend.main.analyze_codebase_structure")
    @patch("backend.main.find_code_patterns")
    def test_scan_codebase_success(self, mock_patterns, mock_structure, client):
        """Test successful codebase scan."""
        mock_structure.return_value = {
            "root": "/test/path",
            "total_files": 10,
            "total_lines": 500,
            "python_files": ["main.py", "utils.py"],
            "test_files": ["test_main.py"],
            "config_files": ["requirements.txt"],
            "directories": ["src", "tests"]
        }

        mock_patterns.return_value = {
            "async_functions": [{"file": "main.py", "line": 10}],
            "class_definitions": [],
            "decorators": []
        }

        response = client.post(
            "/api/codebase/scan",
            json={"codebase_path": "/test/path"}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert data["total_files"] == 10

    def test_scan_nonexistent_codebase(self, client):
        """Test scanning a non-existent codebase."""
        with patch("backend.main.analyze_codebase_structure") as mock_structure:
            mock_structure.side_effect = ValueError("Path does not exist")

            response = client.post(
                "/api/codebase/scan",
                json={"codebase_path": "/nonexistent/path"}
            )

            assert response.status_code == 400


class TestBuildAssistantEndpoint:
    """Tests for the Build Assistant endpoint."""

    @patch("backend.main.analyze_codebase_structure")
    @patch("backend.main.find_code_patterns")
    def test_build_assistant_with_codebase(self, mock_patterns, mock_structure, client):
        """Test Build Assistant with codebase analysis."""
        mock_structure.return_value = {
            "root": "/test/path",
            "total_files": 5,
            "total_lines": 200,
            "python_files": ["agent.py"],
            "test_files": [],
            "config_files": ["requirements.txt"],
            "directories": []
        }

        mock_patterns.return_value = {
            "async_functions": [],
            "imports": [{"file": "agent.py", "line": 1, "content": "import requests"}],
            "error_handling": [{"file": "agent.py", "line": 10, "content": "except Exception:"}]
        }

        response = client.post(
            "/api/build-assistant/analyze",
            json={
                "project_description": "Build an AI agent",
                "knowledge_source": "transcripts",
                "codebase_path": "/test/path"
            }
        )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True

    def test_build_assistant_without_codebase(self, client):
        """Test Build Assistant without codebase."""
        response = client.post(
            "/api/build-assistant/analyze",
            json={
                "project_description": "Build something cool",
                "knowledge_source": "internet"
            }
        )

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True


class TestAgentChatEndpoint:
    """Tests for the agent chat endpoint."""

    @patch("backend.main.youtube_agent")
    def test_chat_with_agent(self, mock_agent, client):
        """Test chatting with the agent."""
        mock_result = Mock()
        mock_result.output = "Hello! I can help you with AI topics."
        mock_agent.run = AsyncMock(return_value=mock_result)

        response = client.post("/api/agent/chat?message=Hello")

        assert response.status_code == 200
        data = response.json()
        assert data["success"] is True
        assert "response" in data
