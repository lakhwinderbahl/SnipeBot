import { apiGet } from '@/lib/api';
import type { Asset } from '@/types';

export default async function AssetDetail({ params }: { params: { assetTag: string } }) {
  const asset = await apiGet<Asset>(`/assets/${params.assetTag}`);
  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Asset {asset.asset_tag}</h1>
      <div className="grid grid-cols-1 gap-3 rounded border bg-white p-4 md:grid-cols-2">
        {Object.entries(asset).map(([k, v]) => (
          <div key={k}>
            <div className="text-xs uppercase text-slate-500">{k.replace('_', ' ')}</div>
            <div>{v ?? '-'}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
