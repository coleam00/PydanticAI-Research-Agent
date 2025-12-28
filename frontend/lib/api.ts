/**
 * API client for DevAgent backend
 */

const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export interface TranscriptLibraryItem {
  id: string;
  video_id: string;
  video_url: string;
  title?: string;
  channel?: string;
  transcript_preview: string;
  word_count: number;
  ai_topics: string[];
  saved_at: string;
  full_transcript?: string;
}

export interface AnalysisResult {
  success: boolean;
  outdated_dependencies: Array<{
    name: string;
    current: string;
    latest: string;
    type: string;
    severity: string;
  }>;
  code_smells: Array<{
    title: string;
    severity: string;
    file: string;
    line: number;
    description: string;
    code: string;
  }>;
  migration_suggestions: Array<{
    title: string;
    description: string;
    benefits: string[];
    effort: string;
  }>;
  documentation_links: Array<{
    title: string;
    url: string;
    icon: string;
  }>;
  tech_stack: string[];
  summary: string;
}

export interface CodebaseScanResult {
  success: boolean;
  root: string;
  total_files: number;
  total_lines: number;
  python_files: number;
  test_files: number;
  config_files: string[];
  tech_stack: string[];
  patterns: Record<string, { count: number; samples: any[] }>;
}

// API Functions

export async function getLibrary(): Promise<TranscriptLibraryItem[]> {
  const res = await fetch(`${API_BASE}/api/library`);
  if (!res.ok) throw new Error('Failed to fetch library');
  return res.json();
}

export async function analyzeVideo(videoUrl: string, saveToLibrary = true) {
  const res = await fetch(`${API_BASE}/api/videos/analyze`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ video_url: videoUrl, save_to_library: saveToLibrary }),
  });
  if (!res.ok) throw new Error('Failed to analyze video');
  return res.json();
}

export async function scanCodebase(codebasePath: string, patterns?: string[]): Promise<CodebaseScanResult> {
  const res = await fetch(`${API_BASE}/api/codebase/scan`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ codebase_path: codebasePath, patterns }),
  });
  if (!res.ok) throw new Error('Failed to scan codebase');
  return res.json();
}

export async function runBuildAssistant(
  projectDescription: string,
  knowledgeSource: 'transcripts' | 'internet',
  codebasePath?: string,
  videoIds?: string[]
): Promise<AnalysisResult> {
  const res = await fetch(`${API_BASE}/api/build-assistant/analyze`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
      project_description: projectDescription,
      knowledge_source: knowledgeSource,
      codebase_path: codebasePath,
      video_ids: videoIds,
    }),
  });
  if (!res.ok) throw new Error('Failed to run analysis');
  return res.json();
}

export async function chatWithAgent(message: string, codebasePath?: string, videoIds?: string[]) {
  const params = new URLSearchParams({ message });
  if (codebasePath) params.append('codebase_path', codebasePath);
  if (videoIds) videoIds.forEach(id => params.append('video_ids', id));

  const res = await fetch(`${API_BASE}/api/agent/chat?${params}`, {
    method: 'POST',
  });
  if (!res.ok) throw new Error('Failed to chat with agent');
  return res.json();
}

export async function deleteLibraryItem(itemId: string) {
  const res = await fetch(`${API_BASE}/api/library/${itemId}`, {
    method: 'DELETE',
  });
  if (!res.ok) throw new Error('Failed to delete item');
  return res.json();
}
