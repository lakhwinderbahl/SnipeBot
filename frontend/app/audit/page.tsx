import { apiGet } from '@/lib/api';

export default async function AuditPage() {
  const records = await apiGet<Array<{ timestamp: string; user: string; action_type: string; success: boolean }>>('/audit');
  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Audit</h1>
      <div className="rounded border bg-white">
        <table className="min-w-full text-sm">
          <thead className="bg-slate-50"><tr><th className="p-2">Time</th><th className="p-2">User</th><th className="p-2">Action</th><th className="p-2">Success</th></tr></thead>
          <tbody>
            {records.map((r, i) => (
              <tr key={i} className="border-t"><td className="p-2">{r.timestamp}</td><td className="p-2">{r.user}</td><td className="p-2">{r.action_type}</td><td className="p-2">{String(r.success)}</td></tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
