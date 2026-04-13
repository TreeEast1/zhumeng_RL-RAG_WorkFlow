import { PageShell } from "@/components/page-shell";

const examples = [
  "data/examples/sample_school_policy.csv",
  "data/examples/sample_major_table.csv",
  "data/examples/sample_qa_pairs.jsonl",
  "data/examples/sample_sft_dataset.jsonl",
  "data/examples/sample_eval_dataset.jsonl"
];

export default function DatasetPage() {
  return (
    <PageShell
      title="Dataset 列表页"
      description="第一阶段展示项目内置样例资产。后续这里将接入导入任务、质量检查和版本管理。"
    >
      <section className="panel">
        <ul className="space-y-3 text-sm">
          {examples.map((item) => (
            <li key={item} className="rounded-2xl bg-slate-100 px-4 py-3">
              {item}
            </li>
          ))}
        </ul>
      </section>
    </PageShell>
  );
}
