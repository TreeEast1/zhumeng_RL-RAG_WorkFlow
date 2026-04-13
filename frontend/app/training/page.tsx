import { PageShell } from "@/components/page-shell";
import { apiGet } from "@/lib/api";

type TrainingConfig = {
  pipeline_name: string;
  train_dataset: string;
  output_dir: string;
  notes: string;
};

export default async function TrainingPage() {
  const config = await apiGet<TrainingConfig>("/training/config");

  return (
    <PageShell
      title="训练配置页"
      description="用于展示后续 SFT / 偏好数据训练工作流的配置入口。"
    >
      <section className="panel space-y-2 text-sm">
        <p>
          <span className="font-medium">Pipeline：</span>
          {config.pipeline_name}
        </p>
        <p>
          <span className="font-medium">训练集：</span>
          {config.train_dataset}
        </p>
        <p>
          <span className="font-medium">输出目录：</span>
          {config.output_dir}
        </p>
        <p>
          <span className="font-medium">备注：</span>
          {config.notes}
        </p>
      </section>
    </PageShell>
  );
}
