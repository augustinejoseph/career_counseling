# Documentation index

This folder explains the **academics counseling** backend for humans and **LLMs** working in the repo.

| Document | Purpose |
|----------|---------|
| [overview.md](overview.md) | What the product is, user flows, design choices |
| [setup-and-environment.md](setup-and-environment.md) | Install, database, env vars, management commands |
| [models-and-domain.md](models-and-domain.md) | Django models, relationships, questionnaire rules |
| [api-reference.md](api-reference.md) | REST routes, auth, request/response shapes |

**Quick LLM orientation:** This is a **Django + Django REST Framework** API-only backend for a **career / academic counseling** questionnaire. Anonymous respondents (`Student`) answer questions; **staff** use JWT-protected admin endpoints and Django Admin. There is **no frontend** in this repository. Question content lives in the DB (loaded via management commands); submission validates every question once and stores answers without a separate “scoring” `Result` model.
