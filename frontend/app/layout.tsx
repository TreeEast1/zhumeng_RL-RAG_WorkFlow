import "./globals.css";

import type { Metadata } from "next";

export const metadata: Metadata = {
  title: "ZhuMeng RL-RAG Workflow",
  description: "强基计划垂直领域 AI 工作流控制台"
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="zh-CN">
      <body>{children}</body>
    </html>
  );
}
