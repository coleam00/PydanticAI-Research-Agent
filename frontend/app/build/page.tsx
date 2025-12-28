'use client';

import { useState } from 'react';
import {
  FileText,
  Brain,
  Code,
  Video,
  Globe,
  Github,
  Sparkles,
  AlertTriangle,
  Rocket,
  CodeXml,
  BookOpen,
  ExternalLink,
  ChevronDown,
  Info,
  Play,
  Save
} from 'lucide-react';
import clsx from 'clsx';

interface Dependency {
  name: string;
  current: string;
  latest: string;
  type: string;
  severity: 'critical' | 'high' | 'medium' | 'low';
}

interface CodeSmell {
  title: string;
  severity: string;
  file: string;
  line: number;
  description: string;
  code: string;
}

export default function BuildAssistant() {
  const [projectDescription, setProjectDescription] = useState('');
  const [knowledgeSource, setKnowledgeSource] = useState<'transcripts' | 'internet'>('transcripts');
  const [analyzeRepo, setAnalyzeRepo] = useState(true);
  const [isAnalyzing, setIsAnalyzing] = useState(false);
  const [showResults, setShowResults] = useState(true); // Show demo results

  // Demo data matching the mockup
  const outdatedDeps: Dependency[] = [
    { name: 'react', current: 'v17.0.2', latest: 'v18.3.1', type: 'Core library', severity: 'critical' },
    { name: 'axios', current: 'v0.21.1', latest: 'v1.6.0', type: 'HTTP Client', severity: 'high' },
  ];

  const codeSmells: CodeSmell[] = [
    {
      title: 'Monolithic Component Pattern',
      severity: 'MEDIUM',
      file: 'src/components/Widget.tsx',
      line: 12,
      description: 'The Widget component handles too many responsibilities (layout, data fetching, presentation). This violates the Single Responsibility Principle.',
      code: `const Widget = ({ title, data, isLoading, error }) => {
  // Problem: Too many conditional returns inside one component
  if (isLoading) return <Spinner />;
  if (error) return <ErrorMessage />;

  return (
    <div className="widget-card">
       <h2>{title}</h2>
       {}
    </div>
  );
};`,
    },
  ];

  const techStack = ['React 17.0', 'TypeScript', 'Tailwind'];

  const docLinks = [
    { title: 'React Composition Patterns', icon: 'code', color: 'text-[#61DAFB]' },
    { title: 'Next.js App Router', icon: 'rocket', color: 'text-slate-900 dark:text-white' },
    { title: 'Security Advisory: React 18', icon: 'security', color: 'text-green-600' },
  ];

  const handleAnalyze = async () => {
    setIsAnalyzing(true);
    // Simulate API call
    await new Promise(resolve => setTimeout(resolve, 2000));
    setShowResults(true);
    setIsAnalyzing(false);
  };

  return (
    <div className="animate-fade-in pb-24">
      {/* Header */}
      <div className="flex flex-col gap-2 mb-8">
        <h2 className="text-3xl md:text-4xl font-black tracking-tight text-slate-900 dark:text-white">
          What are we building today?
        </h2>
        <p className="text-slate-500 dark:text-slate-400 text-lg">
          Define your project and let the agent analyze your resources.
        </p>
      </div>

      {/* Project Description */}
      <div className="flex flex-col gap-8">
        <div className="flex flex-col gap-3">
          <label className="text-base font-bold text-slate-900 dark:text-white flex items-center gap-2">
            <FileText className="size-5 text-primary" />
            Project Description
          </label>
          <div className="relative group">
            <textarea
              value={projectDescription}
              onChange={(e) => setProjectDescription(e.target.value)}
              className="w-full resize-none rounded-xl border border-slate-200 dark:border-border-dark bg-white dark:bg-surface-dark p-5 text-base text-slate-900 dark:text-white placeholder:text-slate-400 dark:placeholder:text-slate-500 focus:border-primary focus:ring-1 focus:ring-primary min-h-[140px] shadow-sm transition-all duration-200"
              placeholder="Describe what you want to build (e.g., A React dashboard for crypto tracking using CoinGecko API, styled with Tailwind CSS)..."
            />
            <div className="absolute bottom-4 right-4 flex gap-2">
              <button className="text-xs bg-slate-100 dark:bg-border-dark text-slate-500 dark:text-slate-400 px-2 py-1 rounded hover:bg-slate-200 dark:hover:bg-slate-700 transition-colors">
                Use Template
              </button>
            </div>
          </div>
        </div>

        {/* Two Column Layout */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
          {/* Knowledge Source */}
          <div className="flex flex-col gap-3">
            <label className="text-base font-bold text-slate-900 dark:text-white flex items-center gap-2">
              <Brain className="size-5 text-primary" />
              Knowledge Source
            </label>
            <div className="flex flex-col gap-3">
              <label
                className={clsx(
                  'relative flex items-start gap-4 p-4 cursor-pointer rounded-xl border transition-all',
                  knowledgeSource === 'transcripts'
                    ? 'border-primary bg-primary/5 dark:bg-primary/10'
                    : 'border-slate-200 dark:border-border-dark bg-white dark:bg-surface-dark hover:border-slate-300 dark:hover:border-slate-600'
                )}
              >
                <input
                  type="radio"
                  name="source"
                  checked={knowledgeSource === 'transcripts'}
                  onChange={() => setKnowledgeSource('transcripts')}
                  className="mt-1 size-4 text-primary border-slate-300 dark:border-slate-600 focus:ring-primary"
                />
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-1">
                    <Video className="size-5 text-primary" />
                    <span className="font-bold text-slate-900 dark:text-white">Analyze Transcripts</span>
                  </div>
                  <p className="text-sm text-slate-500 dark:text-slate-400">
                    Use insights from your processed YouTube videos.
                  </p>
                </div>
              </label>

              <label
                className={clsx(
                  'relative flex items-start gap-4 p-4 cursor-pointer rounded-xl border transition-all',
                  knowledgeSource === 'internet'
                    ? 'border-primary bg-primary/5 dark:bg-primary/10'
                    : 'border-slate-200 dark:border-border-dark bg-white dark:bg-surface-dark hover:border-slate-300 dark:hover:border-slate-600'
                )}
              >
                <input
                  type="radio"
                  name="source"
                  checked={knowledgeSource === 'internet'}
                  onChange={() => setKnowledgeSource('internet')}
                  className="mt-1 size-4 text-primary border-slate-300 dark:border-slate-600 focus:ring-primary"
                />
                <div className="flex-1">
                  <div className="flex items-center gap-2 mb-1">
                    <Globe className="size-5 text-slate-500 dark:text-slate-400" />
                    <span className="font-bold text-slate-900 dark:text-white">Search Internet</span>
                  </div>
                  <p className="text-sm text-slate-500 dark:text-slate-400">
                    Browse documentation and live articles.
                  </p>
                </div>
              </label>
            </div>
          </div>

          {/* Codebase Context */}
          <div className="flex flex-col gap-3">
            <label className="text-base font-bold text-slate-900 dark:text-white flex items-center gap-2">
              <Code className="size-5 text-primary" />
              Codebase Context
            </label>
            <div className="flex flex-col gap-3 h-full">
              <label className="flex items-center justify-between cursor-pointer group">
                <div className="flex items-center gap-2">
                  <input
                    type="checkbox"
                    checked={analyzeRepo}
                    onChange={(e) => setAnalyzeRepo(e.target.checked)}
                    className="rounded border-slate-300 text-primary focus:ring-primary h-4 w-4"
                  />
                  <span className="text-sm font-bold text-slate-900 dark:text-white">
                    Analyze Connected Repo
                  </span>
                </div>
                <button className="text-xs text-primary font-medium hover:underline opacity-80 hover:opacity-100 transition-opacity">
                  Manage Connections
                </button>
              </label>

              {/* GitHub Repo Card */}
              <div className="flex-1 rounded-xl border-2 border-primary bg-primary/5 dark:bg-surface-dark dark:border-primary/60 p-5 flex flex-col justify-between relative overflow-hidden transition-all shadow-sm">
                <div className="absolute top-0 right-0 p-3 opacity-5 pointer-events-none">
                  <Github className="size-24" />
                </div>
                <div className="flex items-start gap-4 relative z-10">
                  <div className="size-11 rounded-xl bg-slate-900 dark:bg-white flex-shrink-0 flex items-center justify-center text-white dark:text-slate-900 shadow-sm">
                    <Github className="size-6" />
                  </div>
                  <div className="flex flex-col min-w-0">
                    <div className="flex items-center gap-2">
                      <h4 className="font-bold text-slate-900 dark:text-white truncate">
                        my-project-repo
                      </h4>
                      <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-green-100 text-green-700 dark:bg-green-500/20 dark:text-green-400 border border-green-200 dark:border-green-500/30">
                        Connected
                      </span>
                    </div>
                    <p className="text-xs text-slate-500 dark:text-slate-400 mt-1">
                      Last synced: Just now
                    </p>
                  </div>
                </div>
                <div className="mt-4 pt-3 border-t border-slate-200/50 dark:border-white/5 flex justify-between items-center relative z-10">
                  <span className="text-xs text-slate-500 dark:text-slate-500">
                    Auto-sync enabled
                  </span>
                  <button className="text-xs font-bold text-slate-700 dark:text-slate-300 hover:text-primary transition-colors flex items-center gap-1">
                    Select Different Repo
                    <ChevronDown className="size-3" />
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        {/* Divider */}
        <div className="w-full border-t border-slate-200 dark:border-border-dark my-2" />

        {/* Analysis Results */}
        {showResults && (
          <section className="flex flex-col gap-6 animate-fade-in">
            <div className="flex items-center justify-between">
              <div className="flex flex-col gap-1">
                <h3 className="text-xl md:text-2xl font-bold text-slate-900 dark:text-white flex items-center gap-2">
                  <Sparkles className="size-6 text-primary" />
                  Analysis Results
                </h3>
                <p className="text-sm text-slate-500 dark:text-slate-400">
                  Generated from codebase scan of <strong>my-project-repo</strong>.
                </p>
              </div>
              <div className="flex gap-2">
                <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-xs font-medium bg-blue-100 text-blue-700 dark:bg-blue-500/10 dark:text-blue-400 border border-blue-200 dark:border-blue-500/20">
                  <span className="size-2 rounded-full bg-blue-500 animate-pulse" />
                  5 Actionable Insights
                </span>
              </div>
            </div>

            <div className="grid grid-cols-1 xl:grid-cols-3 gap-6">
              {/* Main Content */}
              <div className="xl:col-span-2 flex flex-col gap-6">
                {/* Outdated Dependencies */}
                <div className="bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark rounded-xl p-6 shadow-sm">
                  <h4 className="text-base font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
                    <AlertTriangle className="size-5 text-amber-500" />
                    Outdated Dependencies
                  </h4>
                  <div className="flex flex-col gap-3">
                    {outdatedDeps.map((dep) => (
                      <div
                        key={dep.name}
                        className="grid grid-cols-1 md:grid-cols-12 gap-4 items-center p-3 rounded-lg bg-slate-50 dark:bg-background-dark border border-slate-100 dark:border-border-dark"
                      >
                        <div className="md:col-span-5 flex items-center gap-3">
                          <div className="p-2 rounded bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark shrink-0">
                            <Code className="size-5 text-slate-400" />
                          </div>
                          <div>
                            <p className="text-sm font-bold text-slate-900 dark:text-white">{dep.name}</p>
                            <p className="text-xs text-slate-500">{dep.type}</p>
                          </div>
                        </div>
                        <div className="md:col-span-4 flex items-center gap-2 text-xs">
                          <span className="text-slate-500">{dep.current}</span>
                          <span className="text-slate-400">→</span>
                          <span className="text-green-600 dark:text-green-400 font-bold bg-green-50 dark:bg-green-900/20 px-1.5 py-0.5 rounded">
                            {dep.latest}
                          </span>
                        </div>
                        <div className="md:col-span-3 flex items-center justify-between md:justify-end gap-3">
                          <span
                            className={clsx(
                              'px-2 py-1 rounded text-[10px] font-bold tracking-wide uppercase border',
                              dep.severity === 'critical' && 'bg-red-100 text-red-700 dark:bg-red-500/20 dark:text-red-400 border-red-200 dark:border-red-500/30',
                              dep.severity === 'high' && 'bg-amber-100 text-amber-700 dark:bg-amber-500/20 dark:text-amber-400 border-amber-200 dark:border-amber-500/30'
                            )}
                          >
                            {dep.severity}
                          </span>
                          <button className="text-slate-400 hover:text-primary transition-colors" title="View Changelog">
                            <BookOpen className="size-4" />
                          </button>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>

                {/* Migration Suggestion */}
                <div className="bg-gradient-to-r from-blue-50 to-indigo-50 dark:from-blue-900/10 dark:to-indigo-900/10 border border-blue-100 dark:border-blue-800 rounded-xl p-6 shadow-sm relative overflow-hidden">
                  <div className="absolute right-0 top-0 opacity-10 dark:opacity-20 pointer-events-none">
                    <Rocket className="size-32 text-blue-600" />
                  </div>
                  <div className="relative z-10">
                    <h4 className="text-base font-bold text-slate-900 dark:text-white mb-2 flex items-center gap-2">
                      <Rocket className="size-5 text-primary" />
                      Framework Migration Suggestions
                    </h4>
                    <p className="text-sm text-slate-600 dark:text-slate-300 mb-4 max-w-2xl">
                      Your repository is using the legacy <code className="bg-white/50 dark:bg-black/20 px-1 rounded">pages/</code> directory structure. Migrating to the Next.js <strong>App Router</strong> can improve performance and enable React Server Components.
                    </p>
                    <div className="flex flex-wrap gap-3">
                      <a
                        href="#"
                        className="inline-flex items-center gap-2 px-4 py-2 rounded-lg bg-primary hover:bg-blue-600 text-white text-xs font-bold transition-colors shadow-sm"
                      >
                        View Migration Guide
                        <ExternalLink className="size-3" />
                      </a>
                      <a
                        href="#"
                        className="inline-flex items-center gap-2 px-4 py-2 rounded-lg bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark text-slate-700 dark:text-slate-200 text-xs font-bold hover:bg-slate-50 dark:hover:bg-border-dark transition-colors"
                      >
                        <Play className="size-4 text-red-500" />
                        Watch Tutorial
                      </a>
                    </div>
                  </div>
                </div>

                {/* Code Smells */}
                <div className="bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark rounded-xl shadow-sm overflow-hidden">
                  <div className="px-6 py-4 border-b border-slate-200 dark:border-border-dark flex justify-between items-center bg-slate-50/50 dark:bg-background-dark/50">
                    <h4 className="text-base font-bold text-slate-900 dark:text-white flex items-center gap-2">
                      <CodeXml className="size-5 text-blue-500" />
                      Code Smells & Refinements
                    </h4>
                    <span className="text-xs font-bold text-slate-500">1 of 3 issues</span>
                  </div>
                  {codeSmells.map((smell, idx) => (
                    <div key={idx} className="p-6">
                      <div className="flex flex-col md:flex-row md:items-start justify-between gap-4 mb-4">
                        <div>
                          <div className="flex items-center gap-2 mb-1">
                            <h5 className="font-bold text-sm text-slate-900 dark:text-white">{smell.title}</h5>
                            <span className="px-2 py-0.5 rounded text-[10px] font-bold bg-amber-100 text-amber-700 dark:bg-amber-500/20 dark:text-amber-400 border border-amber-200 dark:border-amber-500/30">
                              {smell.severity}
                            </span>
                          </div>
                          <p className="text-sm text-slate-600 dark:text-slate-300">{smell.description}</p>
                        </div>
                        <div className="text-right shrink-0">
                          <p className="text-xs font-mono text-slate-500 bg-slate-100 dark:bg-border-dark px-2 py-1 rounded inline-block">
                            {smell.file}:{smell.line}
                          </p>
                        </div>
                      </div>
                      <div className="relative rounded-lg border border-slate-200 dark:border-border-dark overflow-hidden">
                        <div className="flex border-b border-slate-200 dark:border-border-dark bg-slate-50 dark:bg-background-dark">
                          <div className="px-4 py-2 text-xs font-bold text-slate-600 dark:text-slate-300 border-r border-slate-200 dark:border-border-dark bg-white dark:bg-surface-dark">
                            Current Implementation
                          </div>
                          <div className="px-4 py-2 text-xs font-bold text-slate-500 dark:text-slate-500">
                            Suggested Refactor
                          </div>
                        </div>
                        <div className="bg-[#0d1117] p-4 overflow-x-auto">
                          <pre className="text-xs font-mono leading-relaxed text-slate-300">
                            <code>{smell.code}</code>
                          </pre>
                        </div>
                      </div>
                      <div className="mt-4 flex justify-between items-center">
                        <p className="text-xs text-slate-500 italic">
                          Recommendation: Refactor into <code className="bg-slate-100 dark:bg-border-dark px-1 rounded not-italic font-bold">Widget.Container</code> and <code className="bg-slate-100 dark:bg-border-dark px-1 rounded not-italic font-bold">Widget.View</code>.
                        </p>
                        <button className="text-xs font-bold text-primary hover:underline flex items-center gap-1">
                          See Refactored Example
                          <Code className="size-3" />
                        </button>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              {/* Sidebar */}
              <div className="flex flex-col gap-6">
                {/* Documentation Links */}
                <div className="bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark rounded-xl p-5 shadow-sm">
                  <h5 className="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400 mb-4 flex items-center gap-2">
                    <BookOpen className="size-4" />
                    Relevant Documentation Links
                  </h5>
                  <div className="flex flex-col gap-2">
                    {docLinks.map((link, idx) => (
                      <a
                        key={idx}
                        href="#"
                        className="group flex items-center justify-between p-2 rounded-lg hover:bg-slate-50 dark:hover:bg-border-dark transition-colors"
                      >
                        <div className="flex items-center gap-3 overflow-hidden">
                          <div className={clsx('size-6 rounded flex items-center justify-center',
                            idx === 0 && 'bg-[#61DAFB]/10',
                            idx === 1 && 'bg-black/10 dark:bg-white/10',
                            idx === 2 && 'bg-green-500/10'
                          )}>
                            <Code className={clsx('size-3.5', link.color)} />
                          </div>
                          <span className="text-sm font-medium text-slate-700 dark:text-slate-300 group-hover:text-primary truncate">
                            {link.title}
                          </span>
                        </div>
                        <ExternalLink className="size-4 text-slate-400 group-hover:text-primary" />
                      </a>
                    ))}
                  </div>
                </div>

                {/* Tech Stack */}
                <div className="bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark rounded-xl p-5 shadow-sm">
                  <h5 className="text-xs font-bold uppercase tracking-wider text-slate-500 dark:text-slate-400 mb-4">
                    Repo Tech Stack
                  </h5>
                  <div className="flex flex-wrap gap-2">
                    {techStack.map((tech, idx) => (
                      <div
                        key={idx}
                        className="flex items-center gap-1.5 px-2.5 py-1.5 rounded-lg bg-slate-50 dark:bg-border-dark border border-slate-100 dark:border-slate-700"
                      >
                        <div
                          className={clsx(
                            'size-2 rounded-full',
                            idx === 0 && 'bg-[#61DAFB]',
                            idx === 1 && 'bg-[#3178C6]',
                            idx === 2 && 'bg-[#38B2AC]'
                          )}
                        />
                        <span className="text-xs font-bold text-slate-700 dark:text-slate-200">{tech}</span>
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          </section>
        )}
      </div>

      {/* Sticky Footer */}
      <div className="fixed bottom-0 left-64 right-0 border-t border-slate-200 dark:border-border-dark bg-white/80 dark:bg-surface-dark/90 backdrop-blur-md p-6 z-30">
        <div className="max-w-[1200px] mx-auto flex items-center justify-between gap-4">
          <div className="hidden sm:flex items-center gap-2 text-sm text-slate-500 dark:text-slate-400">
            <Info className="size-4 text-primary" />
            Estimated analysis time: <span className="font-bold text-slate-700 dark:text-slate-300">~2 mins</span>
          </div>
          <div className="flex flex-1 sm:flex-none justify-end gap-3">
            <button className="px-5 py-2.5 rounded-lg border border-slate-200 dark:border-border-dark text-slate-700 dark:text-white font-bold text-sm bg-white dark:bg-border-dark hover:bg-slate-50 dark:hover:bg-slate-700 transition-colors flex items-center gap-2">
              <Save className="size-4" />
              Save Draft
            </button>
            <button
              onClick={handleAnalyze}
              disabled={isAnalyzing}
              className="flex items-center gap-2 px-6 py-2.5 rounded-lg bg-primary hover:bg-blue-600 text-white font-bold text-sm shadow-lg shadow-primary/20 transition-all transform active:scale-95 disabled:opacity-50"
            >
              <Sparkles className="size-5" />
              {isAnalyzing ? 'Analyzing...' : 'Generate Build Plan'}
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
