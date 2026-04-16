# Models and domain

Entity-relationship (conceptual):

```text
QuestionCategory 1──* Question 1──* Option
                              │
Student 1──0..1 Response 1──* Answer *──1 Question
   │                              └──0..1 Option (selected_option)
   └── session_token (UUID)
```

## `questionnaire`

### `QuestionCategory`

- `slug` (unique), `name`
- Optional FK on questions for section labels / admin filters

### `Question`

- `text` — full prompt shown to the user (often prefixed with `1.`, `2.`, … in data)
- `category` — nullable `ForeignKey` → `QuestionCategory`
- `kind` — `QuestionKind`: **`choice`** | **`text`**

### `Option`

- `question` — FK
- `text`
- `is_other` — when true, selecting this option requires **`other_text`** on the answer payload

**Admin rule (enforced in `QuestionAdmin.save_related`):**

- `choice` questions must have **exactly five** options and **at most one** `is_other=True`.
- `text` questions must have **zero** options.

## `responses`

### `Student`

Anonymous respondent (not a Django `User`).

- `full_name`, `phone_number` (validated to E.164 in API), `counsellor_name`
- `session_token` — UUID for tying submit/result to the same browser session
- `created_at`

### `Response`

- `student` — **`OneToOne`**: at most **one submission** per student
- `created_at`

### `Answer`

- `response`, `question` — FKs
- `selected_option` — nullable; required for choice questions in practice
- `other_text` — free text when the chosen option is “Other”
- `free_text` — full answer for **`text`** questions
- **Unique constraint:** `(response, question)` — one row per question per submission

## `users`

No custom models shipped; admin APIs use Django’s **`User`** with **`is_staff=True`** for JWT login.

## `results`

Historical migrations only; **`Result` model removed**. Do not add imports expecting `results.models.Result`.

## Data loading source of truth

- **`questionnaire/management/commands/career_questionnaire_data.py`** — `CAREER_QUESTIONNAIRE` list (`EXPECTED_COUNT = 40`).
- **`questionnaire/management/commands/load_career_questionnaire.py`** — persists categories, questions, options (+ fifth “Other” for each choice row in data).
