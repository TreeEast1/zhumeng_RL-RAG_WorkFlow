import { PageShell } from "@/components/page-shell";
import { apiGet } from "@/lib/api";

type EvalConfig = {
  eval_dataset: string;
  metrics: string[];
  output_dir: string;
};

export default async function EvaluationPage() {
  const config = await apiGet<EvalConfig>("/evaluation/config");

  return (
    <PageShell
      title="评测页面"
      description="查看事实约束导向的评测配置，包括槽位完整率与硬规则错误率等指标。"
    >
      <section className="panel space-y-2 text-sm">
        <p>
          <span className="font-medium">评测集：</span>
          {config.eval_dataset}
        </p>
        <p>
          <span className="font-medium">输出目录：</span>
          {config.output_dir}
        </p>
        <div>
          <p className="font-medium">指标</p>
          <ul className="mt-2 space-y-2">
            {config.metrics.map((metric) => (
              <li key={metric} className="rounded-2xl bg-slate-100 px-4 py-2">
                {metric}
              </li>
            ))}
          </ul>
        </div>
      </section>
    </PageShell>
  );
}
