import Link from 'next/link';

const links = [
  ['Dashboard', '/dashboard'],
  ['Assets', '/assets'],
  ['Reports', '/reports'],
  ['Disposal', '/disposal'],
  ['Audit', '/audit'],
  ['Settings', '/settings']
] as const;

export function Nav() {
  return (
    <nav className="flex gap-3 border-b bg-white p-4 shadow-sm">
      {links.map(([label, href]) => (
        <Link key={href} href={href} className="rounded px-3 py-1 text-sm hover:bg-slate-100">
          {label}
        </Link>
      ))}
    </nav>
  );
}
