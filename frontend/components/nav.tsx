import Link from "next/link";

const links = [
  { href: "/", label: "Dashboard" },
  { href: "/qa", label: "QA 测试" },
  { href: "/rule-check", label: "Rule 校验" },
  { href: "/datasets", label: "Dataset 列表" },
  { href: "/knowledge", label: "知识库" },
  { href: "/training", label: "训练配置" },
  { href: "/evaluation", label: "评测" }
];

export function Nav() {
  return (
    <nav className="rounded-3xl border border-white/60 bg-white/80 p-3 shadow-sm backdrop-blur">
      <div className="flex flex-wrap gap-2">
        {links.map((link) => (
          <Link
            key={link.href}
            href={link.href}
            className="rounded-full bg-ink px-4 py-2 text-sm text-white transition hover:bg-sea"
          >
            {link.label}
          </Link>
        ))}
      </div>
    </nav>
  );
}
