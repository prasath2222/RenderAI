\# RENDER AI Backend – Phase 1 Foundation



This is the \*\*project foundation\*\* – a production‑ready FastAPI skeleton with:



\- Project structure

\- Configuration via environment variables (Pydantic Settings)

\- Logging (console + file)

\- HTTP Basic authentication (single user)

\- CORS and TrustedHost middleware

\- Global error handling

\- Health endpoints (`/health`, `/auth-health`)

\- Dockerfile and docker-compose

\- No ML, no database, no scheduler – just the core.



\## Quick Start



1\. Copy `.env.example` to `.env` and edit as needed.

2\. Build and run:

&#x20;  ```bash

&#x20;  docker-compose up --build

