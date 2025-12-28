import type { Metadata } from 'next';
import './globals.css';
import Sidebar from '@/components/Sidebar';
import Header from '@/components/Header';

export const metadata: Metadata = {
  title: 'DevAgent - AI Code Learning & Verification',
  description: 'Your AI partner for code learning and verification',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="dark">
      <body className="bg-background-light dark:bg-background-dark font-body text-slate-900 dark:text-white transition-colors duration-200">
        <div className="relative flex min-h-screen w-full flex-row overflow-hidden">
          <Sidebar />
          <main className="flex-1 flex flex-col h-screen overflow-y-auto relative">
            <Header />
            <div className="flex-1 w-full max-w-[1200px] mx-auto p-6 md:p-10 flex flex-col gap-8 pb-32">
              {children}
            </div>
          </main>
        </div>
      </body>
    </html>
  );
}
