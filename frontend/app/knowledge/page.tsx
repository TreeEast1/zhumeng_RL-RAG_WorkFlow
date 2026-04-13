import { PageShell } from "@/components/page-shell";
import { apiGet } from "@/lib/api";

type KnowledgeItem = {
  id: number;
  school_name: string;
  year: number;
  province: string;
  school_mode: string;
  admission_mode: string;
  entry_score_type: string;
};

export default async function KnowledgePage() {
  const data = await apiGet<{ items: KnowledgeItem[] }>("/knowledge/list");

  return (
    <PageShell
      title="知识库页面"
      description="展示已入库的学校政策结构化记录。这里的数据会同时服务 QA、规则、训练和评测。"
    >
      <section className="panel overflow-auto">
        <table className="min-w-full text-left text-sm">
          <thead>
            <tr className="border-b border-slate-200">
              <th className="pb-3">学校</th>
              <th className="pb-3">年份</th>
              <th className="pb-3">省份</th>
              <th className="pb-3">模式</th>
              <th className="pb-3">入围方式</th>
              <th className="pb-3">分数类型</th>
            </tr>
          </thead>
          <tbody>
            {data.items.map((item) => (
              <tr key={item.id} className="border-b border-slate-100">
                <td className="py-3">{item.school_name}</td>
                <td className="py-3">{item.year}</td>
                <td className="py-3">{item.province}</td>
                <td className="py-3">{item.school_mode}</td>
                <td className="py-3">{item.admission_mode}</td>
                <td className="py-3">{item.entry_score_type}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </PageShell>
  );
}
