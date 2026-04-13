"use client";

import { useState } from "react";

import { PageShell } from "@/components/page-shell";
import { apiPost } from "@/lib/api";

type QAResponse = {
  answer: string;
  clarification_needed: boolean;
  clarification_question?: string | null;
  structured_hint?: string | null;
  warning?: string | null;
  extracted_slots: Record<string, string | number | null>;
  references: string[];
};

export default function QAPage() {
  const [question, setQuestion] = useState("浙江 2025 北京大学强基入围线是什么分数类型？");
  const [result, setResult] = useState<QAResponse | null>(null);
  const [loading, setLoading] = useState(false);

  async function handleSubmit() {
    setLoading(true);
    try {
      const data = await apiPost<QAResponse>("/qa/ask", { question });
      setResult(data);
    } finally {
      setLoading(false);
    }
  }

  return (
    <PageShell
      title="QA 测试页"
      description="验证槽位抽取、追问逻辑和规则提示。当前是第一阶段 mock 闭环，后续会接入真实检索。"
    >
      <section className="panel space-y-4">
        <textarea
          className="input min-h-32"
          value={question}
          onChange={(event) => setQuestion(event.target.value)}
        />
        <button className="button" onClick={handleSubmit} disabled={loading}>
          {loading ? "请求中..." : "发送问题"}
        </button>
      </section>

      {result && (
        <section className="panel space-y-3">
          <div>
            <h2 className="text-lg font-semibold">回答</h2>
            <p className="mt-2 text-sm leading-6">{result.answer}</p>
          </div>
          <div className="grid gap-4 md:grid-cols-2">
            <div>
              <h3 className="font-medium">槽位</h3>
              <pre className="mt-2 overflow-auto rounded-2xl bg-slate-950 p-4 text-xs text-slate-100">
                {JSON.stringify(result.extracted_slots, null, 2)}
              </pre>
            </div>
            <div className="space-y-2 text-sm">
              <p>
                <span className="font-medium">需要澄清：</span>
                {result.clarification_needed ? "是" : "否"}
              </p>
              <p>
                <span className="font-medium">澄清问题：</span>
                {result.clarification_question || "无"}
              </p>
              <p>
                <span className="font-medium">结构化提示：</span>
                {result.structured_hint || "无"}
              </p>
              <p>
                <span className="font-medium">告警：</span>
                {result.warning || "无"}
              </p>
            </div>
          </div>
        </section>
      )}
    </PageShell>
  );
}
