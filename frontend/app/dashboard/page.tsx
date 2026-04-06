import { SummaryCard } from '@/components/SummaryCard';
import { apiGet } from '@/lib/api';

export default async function DashboardPage() {
  const summary = await apiGet<{
    total_assets: number;
    unassigned_assets: number;
    incomplete_assets: number;
    assets_by_status: Record<string, number>;
  }>('/dashboard/summary');

  return (
    <div className="space-y-6">
      <h1 className="text-2xl font-semibold">Dashboard</h1>
      <div className="grid grid-cols-1 gap-4 md:grid-cols-3">
        <SummaryCard label="Total Assets" value={summary.total_assets} />
        <SummaryCard label="Unassigned" value={summary.unassigned_assets} />
        <SummaryCard label="Incomplete" value={summary.incomplete_assets} />
      </div>
      <div className="rounded border bg-white p-4">
        <h2 className="mb-3 font-medium">Assets by Status</h2>
        <ul className="grid grid-cols-2 gap-2 text-sm md:grid-cols-4">
          {Object.entries(summary.assets_by_status).map(([status, count]) => (
            <li key={status} className="rounded bg-slate-50 p-2">
              {status}: {count}
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}
