'use client';

import { useState } from 'react';
import { apiPost } from '@/lib/api';
import type { Asset } from '@/types';

export default function DisposalPage() {
  const [input, setInput] = useState('');
  const [preview, setPreview] = useState<{ valid_assets: Asset[]; invalid_tags: string[] } | null>(null);
  const [result, setResult] = useState<{ download_path: string; generated_count: number } | null>(null);

  const tags = input.split(/\n|,/).map((s) => s.trim()).filter(Boolean);

  return (
    <div className="space-y-4">
      <h1 className="text-2xl font-semibold">Disposal Workflow</h1>
      <textarea className="h-40 w-full rounded border p-2" value={input} onChange={(e) => setInput(e.target.value)} />
      <div className="flex gap-2">
        <button className="rounded bg-slate-800 px-3 py-2 text-white" onClick={async () => setPreview(await apiPost('/disposal/preview', { asset_tags: tags }))}>
          Preview
        </button>
        <button className="rounded bg-blue-700 px-3 py-2 text-white" onClick={async () => setResult(await apiPost('/disposal/generate', { asset_tags: tags }))}>
          Generate PDFs
        </button>
      </div>
      {preview && (
        <div className="rounded border bg-white p-4">
          <div>Valid assets: {preview.valid_assets.length}</div>
          <div>Invalid tags: {preview.invalid_tags.join(', ') || '-'}</div>
        </div>
      )}
      {result && <div className="rounded border bg-white p-4">Generated {result.generated_count} files. Path: {result.download_path}</div>}
    </div>
  );
}
