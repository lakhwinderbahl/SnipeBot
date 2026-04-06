# SnipeOps Architecture (v1)

## Principles

- Snipe-IT is source of truth.
- Read-only by default except app-owned metadata.
- Deterministic service layer.
- Explicit RBAC and auditability.

## Backend layers

- API routers (`app/api/v1`)
- Schemas (`app/schemas`)
- Services (`app/services`)
- Snipe-IT client (`app/clients/snipeit_client.py`)
- Repositories (`app/repositories`)
- Audit/PDF/documents (`app/services`, `app/documents`)
- Config/core/middleware (`app/core`, `app/middleware`)

## Frontend layers

- Routes (`frontend/app`)
- Components (`frontend/components`)
- API layer (`frontend/lib/api.ts`)
- Types (`frontend/types`)
