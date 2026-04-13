import { ReactNode } from "react";

import { Nav } from "@/components/nav";

export function PageShell({
  title,
  description,
  children
}: {
  title: string;
  description: string;
  children: ReactNode;
}) {
  return (
    <main className="min-h-screen bg-[radial-gradient(circle_at_top_left,_#F4EBD0,_#EEF2FF_45%,_#ffffff_100%)] px-6 py-8 text-ink">
      <div className="mx-auto flex max-w-6xl flex-col gap-6">
        <header className="space-y-3">
          <span className="inline-block rounded-full bg-sea/10 px-3 py-1 text-sm font-medium text-sea">
            强基计划 AI 工作流控制台
          </span>
          <h1 className="text-4xl font-semibold tracking-tight">{title}</h1>
          <p className="max-w-3xl text-base text-ink/75">{description}</p>
        </header>
        <Nav />
        {children}
      </div>
    </main>
  );
}
