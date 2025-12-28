'use client';

import { useState, useEffect } from 'react';
import Link from 'next/link';
import {
  Wrench,
  Library,
  TrendingUp,
  Video,
  Code,
  ArrowRight,
  Sparkles,
  Zap
} from 'lucide-react';

export default function Dashboard() {
  const [stats, setStats] = useState({
    transcripts: 0,
    analyses: 0,
    improvements: 0,
  });

  return (
    <div className="animate-fade-in">
      {/* Hero */}
      <div className="flex flex-col gap-2 mb-8">
        <h2 className="text-3xl md:text-4xl font-black tracking-tight text-slate-900 dark:text-white">
          Welcome to DevAgent
        </h2>
        <p className="text-slate-500 dark:text-slate-400 text-lg">
          Your AI partner for code learning and verification.
        </p>
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <Link
          href="/build"
          className="group p-6 rounded-xl bg-gradient-to-br from-primary/10 to-blue-500/5 border border-primary/20 hover:border-primary/40 transition-all"
        >
          <div className="flex items-center justify-between mb-4">
            <div className="size-12 rounded-xl bg-primary/20 flex items-center justify-center">
              <Wrench className="size-6 text-primary" />
            </div>
            <ArrowRight className="size-5 text-primary opacity-0 group-hover:opacity-100 transition-opacity" />
          </div>
          <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-2">
            Build Assistant
          </h3>
          <p className="text-sm text-slate-500 dark:text-slate-400">
            Analyze codebases and get AI-powered improvement suggestions.
          </p>
        </Link>

        <Link
          href="/library"
          className="group p-6 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark hover:border-primary/40 transition-all"
        >
          <div className="flex items-center justify-between mb-4">
            <div className="size-12 rounded-xl bg-purple-100 dark:bg-purple-500/20 flex items-center justify-center">
              <Library className="size-6 text-purple-600 dark:text-purple-400" />
            </div>
            <ArrowRight className="size-5 text-slate-400 opacity-0 group-hover:opacity-100 transition-opacity" />
          </div>
          <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-2">
            Transcript Library
          </h3>
          <p className="text-sm text-slate-500 dark:text-slate-400">
            Browse and manage your saved YouTube transcripts.
          </p>
        </Link>

        <div className="group p-6 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark">
          <div className="flex items-center justify-between mb-4">
            <div className="size-12 rounded-xl bg-green-100 dark:bg-green-500/20 flex items-center justify-center">
              <TrendingUp className="size-6 text-green-600 dark:text-green-400" />
            </div>
          </div>
          <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-2">
            Quick Stats
          </h3>
          <div className="space-y-2 text-sm">
            <div className="flex justify-between">
              <span className="text-slate-500">Transcripts saved</span>
              <span className="font-bold">{stats.transcripts}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-500">Analyses run</span>
              <span className="font-bold">{stats.analyses}</span>
            </div>
            <div className="flex justify-between">
              <span className="text-slate-500">Improvements found</span>
              <span className="font-bold">{stats.improvements}</span>
            </div>
          </div>
        </div>
      </div>

      {/* Features */}
      <div className="mb-8">
        <h3 className="text-xl font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
          <Sparkles className="size-5 text-primary" />
          What You Can Do
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div className="flex items-start gap-4 p-4 rounded-lg bg-slate-50 dark:bg-background-dark border border-slate-200 dark:border-border-dark">
            <div className="size-10 rounded-lg bg-red-100 dark:bg-red-500/20 flex items-center justify-center flex-shrink-0">
              <Video className="size-5 text-red-600 dark:text-red-400" />
            </div>
            <div>
              <h4 className="font-bold text-slate-900 dark:text-white mb-1">
                Analyze YouTube Videos
              </h4>
              <p className="text-sm text-slate-500 dark:text-slate-400">
                Fetch transcripts from AI tutorials and extract actionable insights.
              </p>
            </div>
          </div>

          <div className="flex items-start gap-4 p-4 rounded-lg bg-slate-50 dark:bg-background-dark border border-slate-200 dark:border-border-dark">
            <div className="size-10 rounded-lg bg-blue-100 dark:bg-blue-500/20 flex items-center justify-center flex-shrink-0">
              <Code className="size-5 text-blue-600 dark:text-blue-400" />
            </div>
            <div>
              <h4 className="font-bold text-slate-900 dark:text-white mb-1">
                Codebase Analysis
              </h4>
              <p className="text-sm text-slate-500 dark:text-slate-400">
                Scan your code for patterns, outdated deps, and improvement opportunities.
              </p>
            </div>
          </div>

          <div className="flex items-start gap-4 p-4 rounded-lg bg-slate-50 dark:bg-background-dark border border-slate-200 dark:border-border-dark">
            <div className="size-10 rounded-lg bg-amber-100 dark:bg-amber-500/20 flex items-center justify-center flex-shrink-0">
              <Zap className="size-5 text-amber-600 dark:text-amber-400" />
            </div>
            <div>
              <h4 className="font-bold text-slate-900 dark:text-white mb-1">
                AI-Powered Suggestions
              </h4>
              <p className="text-sm text-slate-500 dark:text-slate-400">
                Get intelligent recommendations based on video learnings and best practices.
              </p>
            </div>
          </div>

          <div className="flex items-start gap-4 p-4 rounded-lg bg-slate-50 dark:bg-background-dark border border-slate-200 dark:border-border-dark">
            <div className="size-10 rounded-lg bg-green-100 dark:bg-green-500/20 flex items-center justify-center flex-shrink-0">
              <Library className="size-5 text-green-600 dark:text-green-400" />
            </div>
            <div>
              <h4 className="font-bold text-slate-900 dark:text-white mb-1">
                Save & Organize
              </h4>
              <p className="text-sm text-slate-500 dark:text-slate-400">
                Build a library of transcripts and insights for future reference.
              </p>
            </div>
          </div>
        </div>
      </div>

      {/* CTA */}
      <div className="p-6 rounded-xl bg-gradient-to-r from-primary to-blue-600 text-white">
        <div className="flex items-center justify-between">
          <div>
            <h3 className="text-xl font-bold mb-2">Ready to get started?</h3>
            <p className="text-blue-100">
              Analyze your first YouTube video or connect a GitHub repo.
            </p>
          </div>
          <Link
            href="/build"
            className="px-6 py-3 rounded-lg bg-white text-primary font-bold hover:bg-blue-50 transition-colors flex items-center gap-2"
          >
            Start Building
            <ArrowRight className="size-4" />
          </Link>
        </div>
      </div>
    </div>
  );
}
