export type Role = 'admin' | 'technician' | 'manager';

export interface Asset {
  asset_tag: string;
  name?: string | null;
  serial?: string | null;
  assigned_user?: string | null;
  location?: string | null;
  status?: string | null;
  model?: string | null;
  manufacturer?: string | null;
  notes?: string | null;
}
