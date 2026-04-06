'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { apiGet } from '@/lib/api';
import type { Asset } from '@/types';

export default function AssetsPage() {
  const [items, setItems] = useState<Asset[]>([]);
  const [search, setSearch] = useState('');

  useEffect(() => {
    const timer = setTimeout(() => {
      apiGet<{ items: Asset[] }>(`/assets/search?search=${encodeURIComponent(search)}`)
        .then((data) => setItems(data.items))
        .catch(() => setItems([]));
    }, 300);
    return () => clearTimeout(timer);
  }, [search]);

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Assets</h1>
      <input
        className="w-full rounded border p-2"
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        placeholder="Search by tag, serial, or keyword"
      />
      <div className="overflow-x-auto rounded border bg-white">
        <table className="min-w-full text-sm">
          <thead className="bg-slate-50 text-left">
            <tr>
              <th className="p-2">Tag</th>
              <th className="p-2">Name</th>
              <th className="p-2">Serial</th>
              <th className="p-2">User</th>
              <th className="p-2">Location</th>
              <th className="p-2">Status</th>
            </tr>
          </thead>
          <tbody>
            {items.map((asset) => (
              <tr key={asset.asset_tag} className="border-t">
                <td className="p-2">
                  <Link href={`/assets/${asset.asset_tag}`} className="text-blue-700 hover:underline">
                    {asset.asset_tag}
                  </Link>
                </td>
                <td className="p-2">{asset.name ?? '-'}</td>
                <td className="p-2">{asset.serial ?? '-'}</td>
                <td className="p-2">{asset.assigned_user ?? '-'}</td>
                <td className="p-2">{asset.location ?? '-'}</td>
                <td className="p-2">{asset.status ?? '-'}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
