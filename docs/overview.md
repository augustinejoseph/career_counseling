# Project overview

## What this is

A **backend API** for a **career / academic guidance** platform where:

1. **Counselors / admins** (Django `User` with `is_staff=True`) manage content and review submissions via **Django Admin** and **JWT-authenticated** REST endpoints.
2. **Respondents** have **no login**. They start a session, answer a fixed questionnaire, and submit once.

The repository name is `academics_counceling` (spelling as in the path). The Django project package is **`config`** (`DJANGO_SETTINGS_MODULE=config.settings`).

## What this is not

- **No React/Vue/etc. app** in this repo—the frontend is assumed to exist elsewhere.
- **No automated career scoring** in the current design: submissions store raw answers; “results” for the public API are the **saved submission** (answers + timestamps), not a separate ML or points table.

## Core user flow

1. Respondent calls **`POST /api/students/start`** with name, phone, counsellor name → receives `student_id` and `session_token` (UUID).
2. Frontend loads **`GET /api/questions`** (all questions with options; text questions have empty `options`).
3. Respondent submits **`POST /api/responses/submit`** with one answer per question (validated: choice vs text, “Other” requires `other_text`, phone E.164, etc.).
4. Respondent (or frontend) loads **`GET /api/results/{student_id}`** with session token when required—returns the submitted answers snapshot.
5. Staff use **`POST /api/admin/login`** (SimpleJWT) then list students, responses, etc.

## Django apps

| App | Role |
|-----|------|
| **`config`** | Settings, root `urls.py`, WSGI, small exception handler |
| **`questionnaire`** | `QuestionCategory`, `Question`, `Option`; public question list |
| **`responses`** | `Student`, `Response` (one per student), `Answer` |
| **`users`** | Admin-only API views (JWT); no custom user model in `users/models.py` |
| **`results`** | Legacy app label kept for migrations; **no active `Result` model** |

## Questionnaire design (business rules)

- **`Question.kind`**: `choice` (exactly **five** `Option` rows per question in admin validation) or `text` (no options).
- **Choice questions**: four “real” options in product copy plus a fifth **“Other (please describe)”** with `is_other=True` when loaded via `load_career_questionnaire` (see `career_questionnaire_data.py`).
- **Text questions**: answer stored on **`Answer.free_text`**; `selected_option` is null.
- **Submission**: exactly **one** `Response` per `Student` (`OneToOne`); serializer requires an answer row for **every** question ID exactly once.

## Security model (summary)

- Public endpoints are **throttled** (anon + user rate limits in `REST_FRAMEWORK`).
- **`REQUIRE_SESSION_TOKEN`** (default `true`): submit and result retrieval tie to `Student.session_token` to reduce `student_id` guessing/tampering. Can be disabled via env for looser dev/spec parity.
- Admin routes use **`IsAuthenticated` + `IsAdminUser`**; login serializer rejects non-staff users.
