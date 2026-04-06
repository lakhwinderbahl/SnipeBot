.PHONY: backend-test frontend-test up

backend-test:
	cd backend && pytest -q

frontend-test:
	cd frontend && npm test

up:
	docker compose up --build
