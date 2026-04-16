from django.db import models


class QuestionCategory(models.Model):
    """Optional grouping for questions (sections, reporting)."""

    slug = models.SlugField(max_length=64, unique=True, db_index=True)
    name = models.CharField(max_length=128)

    class Meta:
        ordering = ["name"]
        verbose_name_plural = "Question categories"

    def __str__(self):
        return self.name


class QuestionKind(models.TextChoices):
    """Each question is either five fixed choices or a single free-text answer."""

    CHOICE = "choice", "Choice (5 options)"
    TEXT = "text", "Free text"


class Question(models.Model):
    text = models.TextField()
    category = models.ForeignKey(
        QuestionCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="questions",
    )
    kind = models.CharField(
        max_length=16,
        choices=QuestionKind.choices,
        default=QuestionKind.CHOICE,
        db_index=True,
    )

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.id}: {self.text[:50]}"


class Option(models.Model):
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="options",
    )
    text = models.CharField(max_length=512)
    is_other = models.BooleanField(default=False)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return f"{self.text[:40]}"
