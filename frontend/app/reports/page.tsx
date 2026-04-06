import { apiGet } from '@/lib/api';

export default async function ReportsPage() {
  const [unassigned, incomplete, byLocation, byStatus] = await Promise.all([
    apiGet<{ total: number }>('/reports/unassigned'),
    apiGet<{ total: number }>('/reports/incomplete'),
    apiGet<{ counts: Record<string, number> }>('/reports/by-location'),
    apiGet<{ counts: Record<string, number> }>('/reports/by-status')
  ]);

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Reports</h1>
      <div className="grid grid-cols-1 gap-4 md:grid-cols-2">
        <div className="rounded border bg-white p-4">Unassigned Assets: {unassigned.total}</div>
        <div className="rounded border bg-white p-4">Incomplete Assets: {incomplete.total}</div>
      </div>
      <div className="rounded border bg-white p-4">
        <h2 className="font-medium">By Location</h2>
        <pre className="text-xs">{JSON.stringify(byLocation.counts, null, 2)}</pre>
      </div>
      <div className="rounded border bg-white p-4">
        <h2 className="font-medium">By Status</h2>
        <pre className="text-xs">{JSON.stringify(byStatus.counts, null, 2)}</pre>
      </div>
    </div>
  );
}
