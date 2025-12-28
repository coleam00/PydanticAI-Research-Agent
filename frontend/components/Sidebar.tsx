'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import {
  LayoutDashboard,
  Wrench,
  Library,
  Settings,
  Zap,
  User
} from 'lucide-react';
import clsx from 'clsx';

const navItems = [
  { href: '/', label: 'Dashboard', icon: LayoutDashboard },
  { href: '/build', label: 'Build Assistant', icon: Wrench },
  { href: '/library', label: 'Library', icon: Library },
  { href: '/settings', label: 'Settings', icon: Settings },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="flex w-64 flex-col border-r border-slate-200 dark:border-border-dark bg-white dark:bg-surface-dark flex-shrink-0 h-screen sticky top-0">
      <div className="flex flex-col h-full justify-between p-4">
        <div className="flex flex-col gap-4">
          {/* Logo */}
          <div className="flex gap-3 items-center mb-4 px-2">
            <div className="bg-gradient-to-br from-primary to-blue-400 rounded-full size-10 flex items-center justify-center">
              <Zap className="size-5 text-white" />
            </div>
            <div className="flex flex-col">
              <h1 className="text-slate-900 dark:text-white text-base font-bold leading-normal">
                DevAgent
              </h1>
              <p className="text-slate-500 dark:text-slate-400 text-sm font-normal leading-normal">
                Pro Plan
              </p>
            </div>
          </div>

          {/* Navigation */}
          <nav className="flex flex-col gap-2">
            {navItems.map((item) => {
              const isActive = pathname === item.href ||
                (item.href !== '/' && pathname.startsWith(item.href));
              const Icon = item.icon;

              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={clsx(
                    'flex items-center gap-3 px-3 py-2 rounded-lg transition-colors',
                    isActive
                      ? 'bg-primary/10 text-primary dark:bg-border-dark dark:text-white'
                      : 'text-slate-600 dark:text-slate-300 hover:bg-slate-100 dark:hover:bg-border-dark'
                  )}
                >
                  <Icon className="size-5" />
                  <p className="text-sm font-medium leading-normal">{item.label}</p>
                </Link>
              );
            })}
          </nav>
        </div>

        {/* Credits Section */}
        <div className="flex flex-col gap-2">
          <div className="p-4 rounded-xl bg-slate-50 dark:bg-background-dark border border-slate-200 dark:border-border-dark">
            <div className="flex items-center gap-2 mb-2">
              <Zap className="size-5 text-primary" />
              <span className="text-sm font-bold">250 Credits</span>
            </div>
            <div className="w-full bg-slate-200 dark:bg-slate-700 rounded-full h-1.5 mb-2">
              <div
                className="bg-primary h-1.5 rounded-full transition-all"
                style={{ width: '45%' }}
              />
            </div>
            <button className="text-xs text-primary font-bold hover:underline">
              Upgrade Plan
            </button>
          </div>

          {/* User */}
          <div className="flex items-center gap-3 px-2 py-2">
            <div className="size-8 rounded-full bg-gradient-to-br from-purple-500 to-pink-500 flex items-center justify-center">
              <User className="size-4 text-white" />
            </div>
            <span className="text-sm font-medium text-slate-700 dark:text-slate-300">
              Developer
            </span>
          </div>
        </div>
      </div>
    </aside>
  );
}
