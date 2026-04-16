from django.core.management.base import BaseCommand
from django.db import transaction

from questionnaire.models import Option, Question, QuestionCategory, QuestionKind


class Command(BaseCommand):
    help = "Load a small demo questionnaire (idempotent if questions already exist)."

    @transaction.atomic
    def handle(self, *args, **options):
        if Question.objects.exists():
            self.stdout.write(self.style.WARNING("Questions already exist; skipping seed."))
            return

        cat_interests, _ = QuestionCategory.objects.get_or_create(
            slug="interests",
            defaults={"name": "Interests"},
        )
        cat_working, _ = QuestionCategory.objects.get_or_create(
            slug="working-style",
            defaults={"name": "Working style"},
        )
        cat_open, _ = QuestionCategory.objects.get_or_create(
            slug="open-ended",
            defaults={"name": "Open-ended"},
        )

        q1 = Question.objects.create(
            text="Which activities do you enjoy most?",
            category=cat_interests,
            kind=QuestionKind.CHOICE,
        )
        Option.objects.bulk_create(
            [
                Option(question=q1, text="Building apps or automating tasks"),
                Option(question=q1, text="Drawing, UI, or visual storytelling"),
                Option(question=q1, text="Leading teams or organizing people"),
                Option(question=q1, text="Research and writing"),
                Option(question=q1, text="Other", is_other=True),
            ]
        )

        q2 = Question.objects.create(
            text="In group projects, what role fits you best?",
            category=cat_working,
            kind=QuestionKind.CHOICE,
        )
        Option.objects.bulk_create(
            [
                Option(question=q2, text="Implementer / engineer"),
                Option(question=q2, text="Research and presentation design"),
                Option(question=q2, text="Project lead / coordinator"),
                Option(question=q2, text="Note-taker / organizer"),
                Option(question=q2, text="Other", is_other=True),
            ]
        )

        Question.objects.create(
            text="In your own words, what kind of career are you curious about?",
            category=cat_open,
            kind=QuestionKind.TEXT,
        )

        self.stdout.write(self.style.SUCCESS("Demo questions created."))
