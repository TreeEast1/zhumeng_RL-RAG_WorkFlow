"use client";

import { useState } from "react";

import { PageShell } from "@/components/page-shell";
import { apiPost } from "@/lib/api";

type RuleResponse = {
  valid: boolean;
  remark: string;
  warning?: string | null;
};

export default function RuleCheckPage() {
  const [scoreType, setScoreType] = useState("gaokao_raw");
  const [score, setScore] = useState("820");
  const [result, setResult] = useState<RuleResponse | null>(null);

  async function handleValidate() {
    const data = await apiPost<RuleResponse>("/rules/validate-score", {
      score_type: scoreType,
      score: Number(score)
    });
    setResult(data);
  }

  return (
    <PageShell
      title="Rule 校验页"
      description="验证分数是否合法，并在加权分等场景返回显式提醒，避免被误解为高考裸分。"
    >
      <section className="panel grid gap-4 md:grid-cols-3">
        <select className="input" value={scoreType} onChange={(e) => setScoreType(e.target.value)}>
          <option value="gaokao_raw">gaokao_raw</option>
          <option value="weighted_entry">weighted_entry</option>
          <option value="composite_score">composite_score</option>
        </select>
        <input className="input" value={score} onChange={(e) => setScore(e.target.value)} />
        <button className="button" onClick={handleValidate}>
          校验
        </button>
      </section>

      {result && (
        <section className="panel space-y-2 text-sm">
          <p>
            <span className="font-medium">结果：</span>
            {result.valid ? "有效" : "无效"}
          </p>
          <p>
            <span className="font-medium">说明：</span>
            {result.remark}
          </p>
          <p>
            <span className="font-medium">告警：</span>
            {result.warning || "无"}
          </p>
        </section>
      )}
    </PageShell>
  );
}
