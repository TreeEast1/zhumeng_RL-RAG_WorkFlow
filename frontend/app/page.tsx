import Link from "next/link";

import { PageShell } from "@/components/page-shell";

const cards = [
  {
    title: "知识库建设",
    desc: "管理学校政策、专业表、来源链接和结构化导入入口。",
    href: "/knowledge"
  },
  {
    title: "规则引擎",
    desc: "校验分数语义、学校模式和缺槽位场景，先降低硬错误率。",
    href: "/rule-check"
  },
  {
    title: "QA 测试",
    desc: "验证槽位抽取、追问逻辑、规则提示与后续 RAG 扩展接口。",
    href: "/qa"
  },
  {
    title: "训练与评测",
    desc: "为 SFT / 偏好数据、训练配置和事实评测保留统一工作台。",
    href: "/training"
  }
];

export default function HomePage() {
  return (
    <PageShell
      title="ZhuMeng RL-RAG Workflow"
      description="面向强基计划垂直领域的结构化知识库、规则引擎、RAG、微调与评测联合系统。"
    >
      <section className="grid gap-4 md:grid-cols-2">
        {cards.map((card) => (
          <Link key={card.href} href={card.href} className="panel transition hover:-translate-y-1">
            <h2 className="text-2xl font-semibold">{card.title}</h2>
            <p className="mt-3 text-sm leading-6 text-ink/75">{card.desc}</p>
          </Link>
        ))}
      </section>
      <section className="panel grid gap-4 md:grid-cols-3">
        <div>
          <h3 className="text-lg font-semibold">第一阶段目标</h3>
          <p className="mt-2 text-sm text-ink/75">先做底座：结构化数据、规则、接口、原型台和可持续目录。</p>
        </div>
        <div>
          <h3 className="text-lg font-semibold">核心原则</h3>
          <p className="mt-2 text-sm text-ink/75">先减少硬错误，再逐步提升生成质量与自动化能力。</p>
        </div>
        <div>
          <h3 className="text-lg font-semibold">后续扩展</h3>
          <p className="mt-2 text-sm text-ink/75">Chroma 检索、训练编排、评测看板与真实咨询系统接入。</p>
        </div>
      </section>
    </PageShell>
  );
}
