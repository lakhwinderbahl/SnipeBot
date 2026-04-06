const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api/v1';

export async function apiGet<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      'X-User': process.env.NEXT_PUBLIC_DEFAULT_USER || 'demo.user',
      'X-Role': process.env.NEXT_PUBLIC_DEFAULT_ROLE || 'admin'
    },
    cache: 'no-store'
  });

  if (!response.ok) {
    throw new Error(`API error ${response.status}`);
  }

  return response.json() as Promise<T>;
}

export async function apiPost<T>(path: string, body: unknown): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-User': process.env.NEXT_PUBLIC_DEFAULT_USER || 'demo.user',
      'X-Role': process.env.NEXT_PUBLIC_DEFAULT_ROLE || 'admin'
    },
    body: JSON.stringify(body)
  });

  if (!response.ok) {
    throw new Error(`API error ${response.status}`);
  }

  return response.json() as Promise<T>;
}
