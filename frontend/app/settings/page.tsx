'use client';

import { useState } from 'react';
import {
  Settings,
  Key,
  Github,
  Bell,
  Palette,
  Save,
  Check,
  AlertCircle,
  ExternalLink
} from 'lucide-react';
import clsx from 'clsx';

export default function SettingsPage() {
  const [llmProvider, setLlmProvider] = useState('openai');
  const [apiKey, setApiKey] = useState('');
  const [githubConnected, setGithubConnected] = useState(true);
  const [notifications, setNotifications] = useState(true);
  const [theme, setTheme] = useState('dark');
  const [saved, setSaved] = useState(false);

  const handleSave = () => {
    setSaved(true);
    setTimeout(() => setSaved(false), 2000);
  };

  return (
    <div className="animate-fade-in max-w-3xl">
      {/* Header */}
      <div className="flex flex-col gap-2 mb-8">
        <h2 className="text-3xl md:text-4xl font-black tracking-tight text-slate-900 dark:text-white flex items-center gap-3">
          <Settings className="size-8 text-primary" />
          Settings
        </h2>
        <p className="text-slate-500 dark:text-slate-400 text-lg">
          Configure your DevAgent preferences and integrations.
        </p>
      </div>

      <div className="flex flex-col gap-6">
        {/* LLM Configuration */}
        <div className="p-6 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark">
          <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
            <Key className="size-5 text-primary" />
            LLM Configuration
          </h3>

          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-2">
                Provider
              </label>
              <select
                value={llmProvider}
                onChange={(e) => setLlmProvider(e.target.value)}
                className="w-full px-4 py-2.5 rounded-lg border border-slate-200 dark:border-border-dark bg-slate-50 dark:bg-background-dark text-slate-900 dark:text-white focus:border-primary focus:ring-1 focus:ring-primary"
              >
                <option value="openai">OpenAI (GPT-4)</option>
                <option value="anthropic">Anthropic (Claude)</option>
                <option value="google">Google (Gemini)</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-slate-700 dark:text-slate-300 mb-2">
                API Key
              </label>
              <input
                type="password"
                value={apiKey}
                onChange={(e) => setApiKey(e.target.value)}
                placeholder="sk-..."
                className="w-full px-4 py-2.5 rounded-lg border border-slate-200 dark:border-border-dark bg-slate-50 dark:bg-background-dark text-slate-900 dark:text-white placeholder:text-slate-400 focus:border-primary focus:ring-1 focus:ring-primary"
              />
              <p className="text-xs text-slate-500 mt-1">
                Your API key is stored securely and never shared.
              </p>
            </div>
          </div>
        </div>

        {/* GitHub Integration */}
        <div className="p-6 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark">
          <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
            <Github className="size-5" />
            GitHub Integration
          </h3>

          <div className="flex items-center justify-between p-4 rounded-lg bg-slate-50 dark:bg-background-dark border border-slate-200 dark:border-border-dark">
            <div className="flex items-center gap-4">
              <div className="size-12 rounded-xl bg-slate-900 dark:bg-white flex items-center justify-center">
                <Github className="size-6 text-white dark:text-slate-900" />
              </div>
              <div>
                <p className="font-bold text-slate-900 dark:text-white">GitHub Account</p>
                <p className="text-sm text-slate-500">
                  {githubConnected ? 'Connected as @developer' : 'Not connected'}
                </p>
              </div>
            </div>
            <button
              onClick={() => setGithubConnected(!githubConnected)}
              className={clsx(
                'px-4 py-2 rounded-lg font-medium text-sm transition-colors',
                githubConnected
                  ? 'bg-red-100 text-red-700 hover:bg-red-200 dark:bg-red-500/20 dark:text-red-400'
                  : 'bg-primary text-white hover:bg-blue-600'
              )}
            >
              {githubConnected ? 'Disconnect' : 'Connect'}
            </button>
          </div>

          {githubConnected && (
            <div className="mt-4 p-3 rounded-lg bg-green-50 dark:bg-green-500/10 border border-green-200 dark:border-green-500/20 flex items-center gap-2">
              <Check className="size-4 text-green-600 dark:text-green-400" />
              <span className="text-sm text-green-700 dark:text-green-400">
                You have access to 12 repositories
              </span>
            </div>
          )}
        </div>

        {/* Notifications */}
        <div className="p-6 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark">
          <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
            <Bell className="size-5 text-primary" />
            Notifications
          </h3>

          <label className="flex items-center justify-between cursor-pointer">
            <div>
              <p className="font-medium text-slate-900 dark:text-white">Analysis Notifications</p>
              <p className="text-sm text-slate-500">
                Get notified when analysis is complete
              </p>
            </div>
            <button
              onClick={() => setNotifications(!notifications)}
              className={clsx(
                'relative w-12 h-6 rounded-full transition-colors',
                notifications ? 'bg-primary' : 'bg-slate-300 dark:bg-slate-600'
              )}
            >
              <span
                className={clsx(
                  'absolute top-1 w-4 h-4 rounded-full bg-white shadow transition-transform',
                  notifications ? 'left-7' : 'left-1'
                )}
              />
            </button>
          </label>
        </div>

        {/* Appearance */}
        <div className="p-6 rounded-xl bg-white dark:bg-surface-dark border border-slate-200 dark:border-border-dark">
          <h3 className="text-lg font-bold text-slate-900 dark:text-white mb-4 flex items-center gap-2">
            <Palette className="size-5 text-primary" />
            Appearance
          </h3>

          <div className="flex gap-3">
            {['light', 'dark', 'system'].map((t) => (
              <button
                key={t}
                onClick={() => setTheme(t)}
                className={clsx(
                  'flex-1 py-3 px-4 rounded-lg font-medium text-sm capitalize transition-all',
                  theme === t
                    ? 'bg-primary text-white shadow-lg shadow-primary/20'
                    : 'bg-slate-100 dark:bg-border-dark text-slate-700 dark:text-slate-300 hover:bg-slate-200 dark:hover:bg-slate-700'
                )}
              >
                {t}
              </button>
            ))}
          </div>
        </div>

        {/* Danger Zone */}
        <div className="p-6 rounded-xl bg-red-50 dark:bg-red-500/10 border border-red-200 dark:border-red-500/20">
          <h3 className="text-lg font-bold text-red-700 dark:text-red-400 mb-4 flex items-center gap-2">
            <AlertCircle className="size-5" />
            Danger Zone
          </h3>
          <p className="text-sm text-red-600 dark:text-red-300 mb-4">
            These actions are irreversible. Please be certain.
          </p>
          <div className="flex gap-3">
            <button className="px-4 py-2 rounded-lg border border-red-300 dark:border-red-500/30 text-red-700 dark:text-red-400 font-medium text-sm hover:bg-red-100 dark:hover:bg-red-500/20 transition-colors">
              Clear Library
            </button>
            <button className="px-4 py-2 rounded-lg border border-red-300 dark:border-red-500/30 text-red-700 dark:text-red-400 font-medium text-sm hover:bg-red-100 dark:hover:bg-red-500/20 transition-colors">
              Delete Account
            </button>
          </div>
        </div>

        {/* Save Button */}
        <div className="flex justify-end">
          <button
            onClick={handleSave}
            className="flex items-center gap-2 px-6 py-3 rounded-lg bg-primary hover:bg-blue-600 text-white font-bold transition-all shadow-lg shadow-primary/20"
          >
            {saved ? (
              <>
                <Check className="size-5" />
                Saved!
              </>
            ) : (
              <>
                <Save className="size-5" />
                Save Changes
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
}
