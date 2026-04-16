# API reference

Base URL: your host (e.g. `http://127.0.0.1:8000`). Paths below are **without** trailing slashes as routed in `config/urls.py`.

## Public (no JWT)

### `POST /api/students/start`

Creates a `Student` and returns session identifiers.

**Body (JSON):**

```json
{
  "full_name": "string",
  "phone_number": "string (international format, validated)",
  "counsellor_name": "string"
}
```

**Response (201):** `student_id`, `session_token` (UUID string).

---

### `GET /api/questions`

Lists all questions ordered by id, with nested `category` (`null` or `{id, slug, name}`) and `options` (empty array for `text` questions).

---

### `POST /api/responses/submit`

Creates `Response` + `Answer` rows in a transaction.

**Body (JSON):**

- `student_id` (int)
- `session_token` (UUID string) — required when `REQUIRE_SESSION_TOKEN` is true; can also be sent as header `X-Session-Token`
- `answers`: array of **one object per question**, every question id exactly once

**Per answer:**

- **Choice question:** `question_id`, `option_id`; if option is Other → `other_text` required
- **Text question:** `question_id`, `text` (maps to `free_text`)

**Response (201):** `student_id`, `submitted_at`.

---

### `GET /api/results/<student_id>`

Returns the stored submission: `created_at` plus `answers` (question text, kind, option text / `free_text` / `other_text`).

When `REQUIRE_SESSION_TOKEN` is true, send header **`X-Session-Token: <uuid>`**.

---

## Admin (JWT + staff)

Use **`Authorization: Bearer <access_token>`** from login.

### `POST /api/admin/login`

SimpleJWT obtain-pair body: `username`, `password`. **Non-staff users are rejected** by custom serializer.

### `GET /api/admin/students`

Optional query: `?counsellor_name=ExactName` (case-insensitive exact match).

Search filter: `phone_number`, `full_name`, `counsellor_name`.

### `GET /api/admin/students/<pk>`

Student detail including nested submission and answers.

### `GET /api/admin/responses`

List submissions with nested student summary.

### `GET /api/admin/results`

Same underlying list as responses (completed questionnaires); naming kept for API compatibility.

---

## Django Admin

`/admin/` — manage `Question`, `QuestionCategory`, `Option`, `Student`, `Response`, `Answer`, users, etc.

---

## Throttling and auth defaults

- `REST_FRAMEWORK.DEFAULT_THROTTLE_RATES`: anon and user limits (env-overridable).
- `DEFAULT_PERMISSION_CLASSES`: `AllowAny` — per-view permissions tighten admin routes.
- `DEFAULT_AUTHENTICATION_CLASSES`: JWT (admin views use it; public views ignore missing auth).

See also: `sample_api_requests.http` in the repo root.
