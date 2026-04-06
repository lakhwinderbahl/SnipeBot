import { apiGet } from '@/lib/api';

export default async function SettingsPage() {
  const data = await apiGet<{ environment: string; app_version: string; snipeit_base_url: string; roles: Record<string, string[]> }>('/settings/status');

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Settings</h1>
      <div className="rounded border bg-white p-4">
        <div>Environment: {data.environment}</div>
        <div>Version: {data.app_version}</div>
        <div>Snipe-IT URL: {data.snipeit_base_url}</div>
      </div>
      <div className="rounded border bg-white p-4">
        <h2 className="font-medium">Roles</h2>
        <pre className="text-xs">{JSON.stringify(data.roles, null, 2)}</pre>
      </div>
      <div className="rounded border bg-white p-4">Template configuration placeholder.</div>
      <div className="rounded border bg-white p-4">System health placeholder.</div>
    </div>
  );
}
