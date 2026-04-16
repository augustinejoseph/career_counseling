# Generated manually: preserve legacy string category values when switching to FK.

import django.db.models.deletion
from django.db import migrations, models
from django.utils.text import slugify


def forwards_category_data(apps, schema_editor):
    Question = apps.get_model("questionnaire", "Question")
    QuestionCategory = apps.get_model("questionnaire", "QuestionCategory")
    for q in Question.objects.all():
        legacy = (getattr(q, "category_legacy", None) or "").strip()
        if not legacy:
            continue
        slug = (slugify(legacy) or "category")[:64]
        qc, _ = QuestionCategory.objects.get_or_create(
            slug=slug,
            defaults={"name": legacy[:128]},
        )
        q.category_id = qc.pk
        q.save(update_fields=["category_id"])


def backwards_category_data(apps, schema_editor):
    Question = apps.get_model("questionnaire", "Question")
    QuestionCategory = apps.get_model("questionnaire", "QuestionCategory")
    for q in Question.objects.all():
        if q.category_id:
            cat = QuestionCategory.objects.get(pk=q.category_id)
            q.category_legacy = cat.name[:128]
        else:
            q.category_legacy = ""
        q.save(update_fields=["category_legacy"])


class Migration(migrations.Migration):

    dependencies = [
        ("questionnaire", "0002_question_kind_remove_option_value"),
    ]

    operations = [
        migrations.CreateModel(
            name="QuestionCategory",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("slug", models.SlugField(db_index=True, max_length=64, unique=True)),
                ("name", models.CharField(max_length=128)),
            ],
            options={
                "verbose_name_plural": "Question categories",
                "ordering": ["name"],
            },
        ),
        migrations.RenameField(
            model_name="question",
            old_name="category",
            new_name="category_legacy",
        ),
        migrations.AddField(
            model_name="question",
            name="category",
            field=models.ForeignKey(
                blank=True,
                null=True,
                on_delete=django.db.models.deletion.SET_NULL,
                related_name="questions",
                to="questionnaire.questioncategory",
            ),
        ),
        migrations.RunPython(forwards_category_data, backwards_category_data),
        migrations.RemoveField(
            model_name="question",
            name="category_legacy",
        ),
    ]
