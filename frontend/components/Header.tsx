'use client';

import { usePathname } from 'next/navigation';
import { Bell, MessageSquare, Menu, Terminal } from 'lucide-react';

const pageTitles: Record<string, string> = {
  '/': 'Dashboard',
  '/build': 'Build Assistant',
  '/library': 'Library',
  '/settings': 'Settings',
};

export default function Header() {
  const pathname = usePathname();
  const pageTitle = pageTitles[pathname] || 'DevAgent';

  return (
    <header className="flex items-center justify-between whitespace-nowrap border-b border-slate-200 dark:border-border-dark bg-white dark:bg-surface-dark px-8 py-3 sticky top-0 z-20">
      <div className="flex items-center gap-4">
        <button className="size-8 flex items-center justify-center rounded-lg hover:bg-slate-100 dark:hover:bg-border-dark lg:hidden">
          <Menu className="size-5" />
        </button>
        <div className="flex items-center gap-2 text-slate-400 dark:text-slate-500">
          <Terminal className="size-5" />
        </div>
        <div className="flex items-center gap-2 text-sm">
          <a
            href="/"
            className="text-slate-500 dark:text-slate-400 font-medium hover:text-primary transition-colors"
          >
            Dashboard
          </a>
          {pathname !== '/' && (
            <>
              <span className="text-slate-400 dark:text-slate-600 font-medium">/</span>
              <span className="text-slate-900 dark:text-white font-medium">
                {pageTitle}
              </span>
            </>
          )}
        </div>
      </div>

      <div className="flex flex-1 justify-end gap-6 items-center">
        <div className="flex gap-2">
          <button className="flex size-10 cursor-pointer items-center justify-center overflow-hidden rounded-lg bg-slate-50 dark:bg-border-dark text-slate-600 dark:text-white hover:bg-slate-100 dark:hover:bg-slate-700 transition-colors">
            <Bell className="size-5" />
          </button>
          <button className="flex size-10 cursor-pointer items-center justify-center overflow-hidden rounded-lg bg-slate-50 dark:bg-border-dark text-slate-600 dark:text-white hover:bg-slate-100 dark:hover:bg-slate-700 transition-colors">
            <MessageSquare className="size-5" />
          </button>
        </div>
        <div className="w-px h-8 bg-slate-200 dark:bg-border-dark" />
        <div className="size-9 rounded-full bg-gradient-to-br from-purple-500 to-pink-500 cursor-pointer ring-2 ring-transparent hover:ring-primary transition-all" />
      </div>
    </header>
  );
}
