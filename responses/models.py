import uuid

from django.db import models


class Student(models.Model):
    full_name = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=32, db_index=True)
    counsellor_name = models.CharField(max_length=255, db_index=True)
    session_token = models.UUIDField(
        default=uuid.uuid4,
        editable=False,
        unique=True,
        db_index=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} ({self.phone_number})"


class Response(models.Model):
    student = models.OneToOneField(
        Student,
        on_delete=models.CASCADE,
        related_name="submission",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Response #{self.pk} — {self.student_id}"


class Answer(models.Model):
    response = models.ForeignKey(
        Response,
        on_delete=models.CASCADE,
        related_name="answers",
    )
    question = models.ForeignKey(
        "questionnaire.Question",
        on_delete=models.CASCADE,
    )
    selected_option = models.ForeignKey(
        "questionnaire.Option",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
    )
    other_text = models.TextField(blank=True, null=True)
    free_text = models.TextField(blank=True, null=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["response", "question"],
                name="uniq_answer_per_question_per_response",
            ),
        ]

    def __str__(self):
        return f"A{self.pk} Q{self.question_id}"
