# SnipeOps v1 Starter

SnipeOps is a production-minded operational layer on top of Snipe-IT for internal IT asset workflows.

## Monorepo structure

- `backend/` FastAPI application and data/audit/document services.
- `frontend/` Next.js App Router dashboard UI.
- `docs/` architecture docs.
- `output/` generated document artifacts (local dev).

## Backend highlights

- Layered architecture: routers, schemas, services, repositories, clients, documents.
- Snipe-IT client abstraction (`app/clients/snipeit_client.py`) with retries and centralized errors.
- Role-based auth placeholder using headers (`X-User`, `X-Role`).
- Audit logs and generated document records persisted in PostgreSQL.
- Disposal workflow with preview + PDF generation + zip bundling.
- Config via environment variables using Pydantic settings.
- Request correlation ID middleware.

## Frontend highlights

- Next.js App Router pages: dashboard, assets, asset detail, reports, disposal, audit, settings.
- Tailwind-based internal admin look.
- API client abstraction in `frontend/lib/api.ts`.
- Role-aware support ready (currently via API header defaults).

## Run locally

1. Copy env:
   ```bash
   cp .env.example .env
   ```
2. Start stack:
   ```bash
   docker compose up --build
   ```
3. Backend docs: `http://localhost:8000/docs`
4. Frontend: `http://localhost:3000`

## Database migrations

Run migrations from backend container or local Python env:

```bash
cd backend
alembic upgrade head
```

## Testing

```bash
make backend-test
make frontend-test
```

## Security and extension notes

- Snipe-IT remains source of truth; no destructive Snipe-IT writes in v1.
- Generated file paths are sanitized by storage abstraction.
- Future SSO/LDAP/OIDC integration point is `app/auth`.
- Future async/background processing can be added behind service boundaries.

## Assumptions / intentional v1 stubs

- Auth is a production-ready placeholder (header-based), not full SSO.
- Settings page includes placeholders for template config and health details.
- Reports and dashboard currently fetch live snapshots from Snipe-IT instead of local cache.
- File download access control endpoint can be added in v1.1.
