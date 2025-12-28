"""
FastAPI backend for DevAgent - YouTube AI Agent with codebase analysis.
"""

import os
import asyncio
from datetime import datetime
from typing import List, Optional, Dict, Any
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
import uvicorn

# Import our YouTube agent
from youtube_agent.agent import youtube_agent, YouTubeAgentDependencies
from youtube_agent.tools import (
    extract_video_id,
    fetch_transcript,
    analyze_codebase_structure,
    find_code_patterns,
    extract_ai_topics_from_text
)
from youtube_agent.models import VideoTranscript, PriorityLevel


# ============== Pydantic Models for API ==============

class VideoAnalysisRequest(BaseModel):
    """Request to analyze a YouTube video."""
    video_url: str = Field(..., description="YouTube video URL or ID")
    save_to_library: bool = Field(default=True, description="Save transcript to library")


class CodebaseAnalysisRequest(BaseModel):
    """Request to analyze a codebase."""
    codebase_path: str = Field(..., description="Path to the codebase")
    patterns: Optional[List[str]] = Field(default=None, description="Patterns to search for")


class BuildAssistantRequest(BaseModel):
    """Request for the Build Assistant."""
    project_description: str = Field(..., description="What you want to build")
    knowledge_source: str = Field(..., description="'transcripts' or 'internet'")
    codebase_path: Optional[str] = Field(default=None, description="Path to codebase")
    video_ids: Optional[List[str]] = Field(default=None, description="Video IDs to use as knowledge")


class TranscriptLibraryItem(BaseModel):
    """A saved transcript in the library."""
    id: str
    video_id: str
    video_url: str
    title: Optional[str] = None
    channel: Optional[str] = None
    transcript_preview: str
    word_count: int
    ai_topics: List[str]
    saved_at: datetime
    full_transcript: Optional[str] = None


class AnalysisResult(BaseModel):
    """Result from the Build Assistant analysis."""
    success: bool
    outdated_dependencies: List[Dict[str, Any]] = []
    code_smells: List[Dict[str, Any]] = []
    migration_suggestions: List[Dict[str, Any]] = []
    documentation_links: List[Dict[str, Any]] = []
    tech_stack: List[str] = []
    insights: List[Dict[str, Any]] = []
    action_items: List[Dict[str, Any]] = []
    summary: str = ""


# ============== In-Memory Storage (replace with DB in production) ==============

transcript_library: Dict[str, TranscriptLibraryItem] = {}
analysis_cache: Dict[str, AnalysisResult] = {}


# ============== Lifespan ==============

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler."""
    print("🚀 DevAgent API starting...")
    yield
    print("👋 DevAgent API shutting down...")


# ============== FastAPI App ==============

app = FastAPI(
    title="DevAgent API",
    description="AI-powered code learning and verification platform",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ============== API Endpoints ==============

@app.get("/")
async def root():
    """Health check endpoint."""
    return {"status": "ok", "service": "DevAgent API", "version": "1.0.0"}


@app.get("/api/health")
async def health_check():
    """Detailed health check."""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "library_count": len(transcript_library)
    }


# ---------- Library Endpoints ----------

@app.get("/api/library", response_model=List[TranscriptLibraryItem])
async def get_library():
    """Get all saved transcripts from the library."""
    return list(transcript_library.values())


@app.get("/api/library/{item_id}", response_model=TranscriptLibraryItem)
async def get_library_item(item_id: str):
    """Get a specific transcript from the library."""
    if item_id not in transcript_library:
        raise HTTPException(status_code=404, detail="Transcript not found")
    return transcript_library[item_id]


@app.delete("/api/library/{item_id}")
async def delete_library_item(item_id: str):
    """Delete a transcript from the library."""
    if item_id not in transcript_library:
        raise HTTPException(status_code=404, detail="Transcript not found")
    del transcript_library[item_id]
    return {"success": True, "message": "Transcript deleted"}


# ---------- Video Analysis Endpoints ----------

@app.post("/api/videos/analyze")
async def analyze_video(request: VideoAnalysisRequest):
    """Analyze a YouTube video and optionally save to library."""
    try:
        video_id = extract_video_id(request.video_url)
        transcript = await fetch_transcript(video_id)

        # Extract AI topics
        ai_topics = extract_ai_topics_from_text(transcript.full_text)

        # Create library item
        item_id = f"{video_id}_{int(datetime.now().timestamp())}"
        library_item = TranscriptLibraryItem(
            id=item_id,
            video_id=video_id,
            video_url=transcript.video_info.url,
            title=transcript.video_info.title,
            channel=transcript.video_info.channel,
            transcript_preview=transcript.full_text[:500] + "..." if len(transcript.full_text) > 500 else transcript.full_text,
            word_count=len(transcript.full_text.split()),
            ai_topics=ai_topics,
            saved_at=datetime.now(),
            full_transcript=transcript.full_text
        )

        # Save to library if requested
        if request.save_to_library:
            transcript_library[item_id] = library_item

        return {
            "success": True,
            "video_id": video_id,
            "library_id": item_id if request.save_to_library else None,
            "word_count": library_item.word_count,
            "ai_topics": ai_topics,
            "preview": library_item.transcript_preview
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ---------- Codebase Analysis Endpoints ----------

@app.post("/api/codebase/scan")
async def scan_codebase(request: CodebaseAnalysisRequest):
    """Scan a codebase and return structure analysis."""
    try:
        structure = analyze_codebase_structure(request.codebase_path)
        patterns = find_code_patterns(request.codebase_path, request.patterns)

        # Detect tech stack
        tech_stack = []
        for config_file in structure.get("config_files", []):
            if "package.json" in config_file:
                tech_stack.append("Node.js")
            if "requirements.txt" in config_file or "pyproject.toml" in config_file:
                tech_stack.append("Python")
            if "tsconfig" in config_file:
                tech_stack.append("TypeScript")

        # Add detected patterns
        if patterns.get("async_functions"):
            tech_stack.append("Async/Await")
        if any("react" in f.lower() for f in structure.get("python_files", [])):
            tech_stack.append("React")

        return {
            "success": True,
            "root": structure["root"],
            "total_files": structure["total_files"],
            "total_lines": structure["total_lines"],
            "python_files": len(structure["python_files"]),
            "test_files": len(structure["test_files"]),
            "config_files": structure["config_files"],
            "tech_stack": list(set(tech_stack)),
            "patterns": {
                name: {"count": len(items), "samples": items[:3]}
                for name, items in patterns.items()
            }
        }

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


# ---------- Build Assistant Endpoints ----------

@app.post("/api/build-assistant/analyze", response_model=AnalysisResult)
async def build_assistant_analyze(request: BuildAssistantRequest):
    """
    Main Build Assistant endpoint - analyzes project based on knowledge sources.
    """
    try:
        result = AnalysisResult(success=True)

        # Get knowledge from transcripts if selected
        insights_text = ""
        if request.knowledge_source == "transcripts" and request.video_ids:
            for vid_id in request.video_ids:
                for item in transcript_library.values():
                    if item.video_id == vid_id:
                        insights_text += item.full_transcript or ""
                        break

        # Analyze codebase if provided
        if request.codebase_path:
            try:
                structure = analyze_codebase_structure(request.codebase_path)
                patterns = find_code_patterns(request.codebase_path)

                # Detect tech stack
                result.tech_stack = []
                for f in structure.get("python_files", []):
                    if "react" in f.lower():
                        result.tech_stack.append("React")
                    if "next" in f.lower():
                        result.tech_stack.append("Next.js")

                if structure.get("config_files"):
                    for cf in structure["config_files"]:
                        if "typescript" in cf.lower() or "tsconfig" in cf.lower():
                            result.tech_stack.append("TypeScript")
                        if "tailwind" in cf.lower():
                            result.tech_stack.append("Tailwind CSS")

                result.tech_stack = list(set(result.tech_stack))

                # Generate mock outdated dependencies (in real app, parse package.json)
                result.outdated_dependencies = [
                    {
                        "name": "react",
                        "current": "17.0.2",
                        "latest": "18.3.1",
                        "type": "Core library",
                        "severity": "critical"
                    },
                    {
                        "name": "axios",
                        "current": "0.21.1",
                        "latest": "1.6.0",
                        "type": "HTTP Client",
                        "severity": "high"
                    }
                ]

                # Generate code smells from patterns
                for pattern in patterns.get("error_handling", [])[:3]:
                    if "except Exception" in pattern.get("content", ""):
                        result.code_smells.append({
                            "title": "Broad Exception Handling",
                            "severity": "medium",
                            "file": pattern["file"],
                            "line": pattern["line"],
                            "description": "Catching broad Exception class. Consider catching specific exceptions.",
                            "code": pattern["content"]
                        })

                # Check for async patterns
                async_count = len(patterns.get("async_functions", []))
                sync_patterns = [p for p in patterns.get("imports", []) if "requests" in p.get("content", "")]
                if sync_patterns and async_count > 0:
                    result.code_smells.append({
                        "title": "Mixed Sync/Async Patterns",
                        "severity": "medium",
                        "file": sync_patterns[0]["file"],
                        "line": sync_patterns[0]["line"],
                        "description": "Using synchronous 'requests' in an async codebase. Consider using 'httpx' for async HTTP.",
                        "code": sync_patterns[0]["content"]
                    })

                # Migration suggestions
                result.migration_suggestions = [
                    {
                        "title": "Framework Migration Opportunity",
                        "description": "Consider migrating to the latest patterns for improved performance.",
                        "benefits": ["Better performance", "Modern features", "Improved DX"],
                        "effort": "Medium"
                    }
                ]

                # Documentation links
                result.documentation_links = [
                    {"title": "React Composition Patterns", "url": "#", "icon": "code"},
                    {"title": "PydanticAI Documentation", "url": "https://ai.pydantic.dev", "icon": "rocket"},
                    {"title": "Async Best Practices", "url": "#", "icon": "security"}
                ]

            except Exception as e:
                result.summary = f"Codebase analysis partial: {str(e)}"

        # Use the YouTube agent for deeper analysis if we have context
        if insights_text or request.project_description:
            deps = YouTubeAgentDependencies(codebase_path=request.codebase_path)

            prompt = f"""
Based on the project description: "{request.project_description}"

Provide:
1. 3-5 key insights for building this
2. 3-5 actionable items with steps

Keep responses concise and practical.
"""
            try:
                agent_result = await youtube_agent.run(prompt, deps=deps)
                result.summary = agent_result.output[:1000]
            except Exception as e:
                result.summary = f"Analysis complete with {len(result.code_smells)} code smells found."

        return result

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ---------- Agent Chat Endpoint ----------

@app.post("/api/agent/chat")
async def agent_chat(
    message: str,
    codebase_path: Optional[str] = None,
    video_ids: Optional[List[str]] = None
):
    """Chat with the YouTube AI agent."""
    try:
        deps = YouTubeAgentDependencies(codebase_path=codebase_path)

        # Add transcript context if video IDs provided
        context = ""
        if video_ids:
            for vid_id in video_ids:
                for item in transcript_library.values():
                    if item.video_id == vid_id:
                        context += f"\n\nTranscript from {item.title or item.video_id}:\n{item.transcript_preview}"

        full_prompt = message
        if context:
            full_prompt = f"Context from saved transcripts:{context}\n\nUser question: {message}"

        result = await youtube_agent.run(full_prompt, deps=deps)

        return {
            "success": True,
            "response": result.output
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


# ============== Run Server ==============

if __name__ == "__main__":
    uvicorn.run(
        "backend.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
