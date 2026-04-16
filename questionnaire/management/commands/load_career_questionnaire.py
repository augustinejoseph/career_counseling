"""
Load the 40-question career questionnaire from ``career_questionnaire_data``.

Usage:
  python manage.py load_career_questionnaire
  python manage.py load_career_questionnaire --replace

``--replace`` deletes ALL questions (and options) and reloads. Refused if any
submissions exist, to avoid orphaning answers.
"""

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from questionnaire.management.commands.career_questionnaire_data import (
    EXPECTED_COUNT,
    all_question_rows,
)
from questionnaire.models import Option, Question, QuestionCategory, QuestionKind
from responses.models import Response

OTHER_OPTION = "Other (please describe)"


class Command(BaseCommand):
    help = "Load career questionnaire questions from career_questionnaire_data.py"

    def add_arguments(self, parser):
        parser.add_argument(
            "--replace",
            action="store_true",
            help="Delete all questions and reload (only if there are zero submissions).",
        )

    @transaction.atomic
    def handle(self, *args, **options):
        rows = all_question_rows()
        if not rows:
            raise CommandError(
                "No question rows defined. Edit career_questionnaire_data.py."
            )

        nums = [r["num"] for r in rows]
        if sorted(nums) != list(range(1, EXPECTED_COUNT + 1)):
            raise CommandError(
                f"Expected question nums 1..{EXPECTED_COUNT}; got {nums[:15]}{'...' if len(nums) > 15 else ''}"
            )

        marker = "1. When you're learning something new"
        if options["replace"]:
            if Response.objects.exists():
                raise CommandError(
                    "Cannot use --replace while questionnaire submissions exist. "
                    "Export data if needed, then clear responses before replacing questions."
                )
            n_deleted, detail = Question.objects.all().delete()
            if n_deleted:
                self.stdout.write(
                    self.style.WARNING(
                        f"Removed {n_deleted} row(s) total (questions, options, etc.): {detail}"
                    )
                )
        else:
            if Question.objects.filter(text__startswith=marker).exists():
                self.stdout.write(
                    self.style.WARNING(
                        "Career questionnaire already present (detected Q1). "
                        "Use --replace to reload from data file."
                    )
                )
                return
            if Question.objects.exists():
                raise CommandError(
                    "This database already has questions from another source. "
                    "Use --replace to wipe all questions and load this file "
                    "(only allowed when there are zero submissions)."
                )

        categories: dict[str, QuestionCategory] = {}

        for row in rows:
            slug = row["category_slug"]
            if slug not in categories:
                categories[slug], _ = QuestionCategory.objects.get_or_create(
                    slug=slug,
                    defaults={"name": row["category_name"][:128]},
                )

            kind = row["kind"]
            q = Question.objects.create(
                text=row["text"].strip(),
                category=categories[slug],
                kind=kind,
            )

            if kind == QuestionKind.TEXT:
                if row.get("options"):
                    raise CommandError(
                        f"Question {row.get('num')}: text questions must have empty options."
                    )
                continue

            stems = row["options"]
            if len(stems) != 4:
                raise CommandError(
                    f"Question {row.get('num')}: expected 4 choice stems, got {len(stems)}."
                )
            bulk = [
                Option(question=q, text=t, is_other=False) for t in stems
            ]
            bulk.append(
                Option(question=q, text=OTHER_OPTION, is_other=True),
            )
            Option.objects.bulk_create(bulk)

        self.stdout.write(
            self.style.SUCCESS(
                f"Loaded {len(rows)} question(s) "
                f"({sum(1 for r in rows if r['kind'] == QuestionKind.CHOICE)} choice, "
                f"{sum(1 for r in rows if r['kind'] == QuestionKind.TEXT)} text)."
            )
        )
