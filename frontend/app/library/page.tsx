'use client';

import { useState } from 'react';
import {
  Library,
  Video,
  Search,
  Plus,
  Trash2,
  ExternalLink,
  Clock,
  Tag,
  FileText,
  Play
} from 'lucide-react';
import clsx from 'clsx';

interface TranscriptItem {
  id: string;
  video_id: string;
  title: string;
  channel: string;
  preview: string;
  word_count: number;
  ai_topics: string[];
  saved_at: string;
}

export default function LibraryPage() {
  const [searchQuery, setSearchQuery] = useState('');
  const [showAddModal, setShowAddModal] = useState(false);
  const [videoUrl, setVideoUrl] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  // Demo data
  const [transcripts, setTranscripts] = useState<TranscriptItem[]>([
    {
      id: '1',
      video_id: 'abc123',
      title: 'Building AI Agents with PydanticAI - Complete Guide',
      channel: 'AI Engineering',
      preview: 'In this video, we explore how to build production-ready AI agents using PydanticAI framework. We cover tool creation, dependency injection, and testing patterns...',
      word_count: 8500,
      ai_topics: ['agents', 'llm', 'tool_use'],
      saved_at: '2024-12-28T10:30:00Z',
    },
    {
      id: '2',
      video_id: 'def456',
      title: 'RAG from Scratch - Vector Databases Explained',
      channel: 'Machine Learning Street Talk',
      preview: 'Understanding Retrieval Augmented Generation from first principles. We build a complete RAG system using embeddings and vector search...',
      word_count: 12000,
      ai_topics: ['rag', 'embeddings', 'llm'],
      saved_at: '2024-12-27T15:45:00Z',
    },
    {
      id: '3',
      video_id: 'ghi789',
      title: 'Fine-tuning LLMs with LoRA - Practical Tutorial',
      channel: 'Weights & Biases',
      preview: 'Learn how to fine-tune large language models efficiently using Low-Rank Adaptation (LoRA). We cover the theory and implementation...',
      word_count: 9200,
      ai_topics: ['fine_tuning', 'llm'],
      saved_at: '2024-12-26T09:15:00Z',
    },
  ]);

  const handleAddVideo = async () => {
    if (!videoUrl.trim()) return;
    setIsLoading(true);

    // Simulate API call
    await new Promise(resolve => setTimeout(resolve, 2000));

    const newTranscript: TranscriptItem = {
      id: Date.now().toString(),
      video_id: 'new_' + Date.now(),
      title: 'New Video Analysis',
      channel: 'YouTube Channel',
      preview: 'Transcript content will appear here after processing...',
      word_count: 0,
      ai_topics: [],
      saved_at: new Date().toISOString(),
    };

    setTranscripts([newTranscript, ...transcripts]);
    setVideoUrl('');
    setShowAddModal(false);
    setIsLoading(false);
  };

  const handleDelete = (id: string) => {
    setTranscripts(transcripts.filter(t => t.id !== id));
  };

  const filteredTranscripts = transcripts.filter(t =>
    t.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
    t.channel.toLowerCase().includes(searchQuery.toLowerCase()) ||
    t.ai_topics.some(topic => topic.toLowerCase().includes(searchQuery.toLowerCase()))
  );

  const topicColors: Record<string, string> = {
    agents: 'bg-purple-100 text-purple-700 dark:bg-purple-500/20 dark:text-purple-400',
    llm: 'bg-blue-100 text-blue-700 dark:bg-blue-500/20 dark:text-blue-400',
    rag: 'bg-green-100 text-green-700 dark:bg-green-500/20 dark:text-green-400',
    embeddings: 'bg-amber-100 text-amber-700 dark:bg-amber-500/20 dark:text-amber-400',
    fine_tuning: 'bg-red-100 text-red-700 dark:bg-red-500/20 dark:text-red-400',
    tool_use: 'bg-indigo-100 text-indigo-700 dark:bg-indigo-500/20 dark:text-indigo-400',
  };

  return (
    <div className="animate-fade-in">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-8">
        <div>
          <h2 className="text-3xl md:text-4xl font-black tracking-tight text-slate-900 dark:text-white flex items-center gap-3">
            <Library className="size-8 text-primary" />
            Transcript Library
          </h2>
          <p className="text-slate-500 dark:text-slate-400 text-lg mt-2">
            Your saved YouTube transcripts and AI insights.
          </p>
        </div>
        <button
          onClick={() => setShowAddModal(true)}
          className="flex items-center gap-2 px-5 py-2.5 rounded-lg bg-primary hover:bg-blue-600 text-white font-bold text-sm shadow-lg shadow-primary/20 transition-all"
        >
          <Plus className="size-5" />
          Add Video
        </button>
      </div>

      {/* Search */}
      <div className="relative mb-6">
        <Search className="absolute left-4 top-1/2 -translate-y-1/2 size-5 text-slate-400" />
        <input
          type="text"
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          placeholder="Search transcripts by title, channel, or topic..."
          className="w-full pl-12 pr-4 py-3 rounded-xl border border-slate-200 dark:border-border-dark bg-white dark:bg-surface-dark text-slate-900 dark:text-white placeholder:text-slate-400 focus:border-primary focus:ring-1 focus:ring-primary"
        />
      </div>

      {/* Stats */}
      <div className="grid grid-cols-3 gap-4 mb-8">
        <div className="p-4 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark">
          <div className="flex items-center gap-3">
            <div className="size-10 rounded-lg bg-primary/10 flex items-center justify-center">
              <Video className="size-5 text-primary" />
            </div>
            <div>
              <p className="text-2xl font-bold text-slate-900 dark:text-white">{transcripts.length}</p>
              <p className="text-xs text-slate-500">Videos Saved</p>
            </div>
          </div>
        </div>
        <div className="p-4 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark">
          <div className="flex items-center gap-3">
            <div className="size-10 rounded-lg bg-green-100 dark:bg-green-500/20 flex items-center justify-center">
              <FileText className="size-5 text-green-600 dark:text-green-400" />
            </div>
            <div>
              <p className="text-2xl font-bold text-slate-900 dark:text-white">
                {Math.round(transcripts.reduce((acc, t) => acc + t.word_count, 0) / 1000)}k
              </p>
              <p className="text-xs text-slate-500">Total Words</p>
            </div>
          </div>
        </div>
        <div className="p-4 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark">
          <div className="flex items-center gap-3">
            <div className="size-10 rounded-lg bg-purple-100 dark:bg-purple-500/20 flex items-center justify-center">
              <Tag className="size-5 text-purple-600 dark:text-purple-400" />
            </div>
            <div>
              <p className="text-2xl font-bold text-slate-900 dark:text-white">
                {new Set(transcripts.flatMap(t => t.ai_topics)).size}
              </p>
              <p className="text-xs text-slate-500">AI Topics</p>
            </div>
          </div>
        </div>
      </div>

      {/* Transcript List */}
      <div className="flex flex-col gap-4">
        {filteredTranscripts.length === 0 ? (
          <div className="text-center py-12 text-slate-500">
            <Library className="size-12 mx-auto mb-4 opacity-50" />
            <p className="text-lg font-medium">No transcripts found</p>
            <p className="text-sm">Add a YouTube video to get started.</p>
          </div>
        ) : (
          filteredTranscripts.map((transcript) => (
            <div
              key={transcript.id}
              className="group p-5 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark hover:border-primary/30 transition-all"
            >
              <div className="flex items-start justify-between gap-4">
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-3 mb-2">
                    <div className="size-10 rounded-lg bg-red-100 dark:bg-red-500/20 flex items-center justify-center flex-shrink-0">
                      <Play className="size-5 text-red-600 dark:text-red-400" />
                    </div>
                    <div className="min-w-0">
                      <h3 className="font-bold text-slate-900 dark:text-white truncate">
                        {transcript.title}
                      </h3>
                      <p className="text-sm text-slate-500">{transcript.channel}</p>
                    </div>
                  </div>

                  <p className="text-sm text-slate-600 dark:text-slate-300 mb-3 line-clamp-2">
                    {transcript.preview}
                  </p>

                  <div className="flex flex-wrap items-center gap-2">
                    {transcript.ai_topics.map((topic) => (
                      <span
                        key={topic}
                        className={clsx(
                          'px-2 py-0.5 rounded text-xs font-medium',
                          topicColors[topic] || 'bg-slate-100 text-slate-700 dark:bg-slate-700 dark:text-slate-300'
                        )}
                      >
                        {topic.replace('_', ' ')}
                      </span>
                    ))}
                    <span className="text-xs text-slate-400 flex items-center gap-1">
                      <Clock className="size-3" />
                      {new Date(transcript.saved_at).toLocaleDateString()}
                    </span>
                    <span className="text-xs text-slate-400">
                      {transcript.word_count.toLocaleString()} words
                    </span>
                  </div>
                </div>

                <div className="flex items-center gap-2 opacity-0 group-hover:opacity-100 transition-opacity">
                  <a
                    href={`https://youtube.com/watch?v=${transcript.video_id}`}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="p-2 rounded-lg hover:bg-slate-100 dark:hover:bg-border-dark transition-colors"
                    title="Open on YouTube"
                  >
                    <ExternalLink className="size-4 text-slate-500" />
                  </a>
                  <button
                    onClick={() => handleDelete(transcript.id)}
                    className="p-2 rounded-lg hover:bg-red-50 dark:hover:bg-red-500/10 transition-colors"
                    title="Delete"
                  >
                    <Trash2 className="size-4 text-red-500" />
                  </button>
                </div>
              </div>
            </div>
          ))
        )}
      </div>

      {/* Add Video Modal */}
      {showAddModal && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <div className="bg-white dark:bg-surface-dark rounded-2xl p-6 w-full max-w-md shadow-2xl">
            <h3 className="text-xl font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
              <Video className="size-6 text-primary" />
              Add YouTube Video
            </h3>
            <p className="text-sm text-slate-500 dark:text-slate-400 mb-4">
              Paste a YouTube URL to fetch and analyze the transcript.
            </p>
            <input
              type="text"
              value={videoUrl}
              onChange={(e) => setVideoUrl(e.target.value)}
              placeholder="https://youtube.com/watch?v=..."
              className="w-full px-4 py-3 rounded-xl border border-slate-200 dark:border-border-dark bg-slate-50 dark:bg-background-dark text-slate-900 dark:text-white placeholder:text-slate-400 focus:border-primary focus:ring-1 focus:ring-primary mb-4"
            />
            <div className="flex gap-3">
              <button
                onClick={() => setShowAddModal(false)}
                className="flex-1 px-4 py-2.5 rounded-lg border border-slate-200 dark:border-border-dark text-slate-700 dark:text-slate-300 font-medium hover:bg-slate-50 dark:hover:bg-border-dark transition-colors"
              >
                Cancel
              </button>
              <button
                onClick={handleAddVideo}
                disabled={isLoading || !videoUrl.trim()}
                className="flex-1 px-4 py-2.5 rounded-lg bg-primary hover:bg-blue-600 text-white font-bold transition-colors disabled:opacity-50 flex items-center justify-center gap-2"
              >
                {isLoading ? (
                  <>
                    <div className="size-4 border-2 border-white/30 border-t-white rounded-full animate-spin" />
                    Processing...
                  </>
                ) : (
                  <>
                    <Plus className="size-4" />
                    Add Video
                  </>
                )}
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}
