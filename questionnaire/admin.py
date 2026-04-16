from django.contrib import admin
from django.core.exceptions import ValidationError

from questionnaire.models import Option, Question, QuestionCategory, QuestionKind


@admin.register(QuestionCategory)
class QuestionCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "slug")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


class OptionInline(admin.TabularInline):
    model = Option
    extra = 0


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("id", "short_text", "category", "kind")
    list_filter = ("category", "kind")
    search_fields = ("text",)
    autocomplete_fields = ("category",)
    inlines = (OptionInline,)

    @staticmethod
    def short_text(obj):
        return (obj.text[:60] + "…") if len(obj.text) > 60 else obj.text

    def save_related(self, request, form, formsets, change):
        super().save_related(request, form, formsets, change)
        obj: Question = form.instance
        obj.refresh_from_db()
        n_opts = obj.options.count()
        if obj.kind == QuestionKind.CHOICE:
            if n_opts != 5:
                raise ValidationError(
                    "Choice questions must have exactly 5 options "
                    f"(this question has {n_opts})."
                )
            if obj.options.filter(is_other=True).count() > 1:
                raise ValidationError('At most one option may be marked "Other".')
        elif obj.kind == QuestionKind.TEXT:
            if n_opts != 0:
                raise ValidationError("Free-text questions cannot have options.")


@admin.register(Option)
class OptionAdmin(admin.ModelAdmin):
    list_display = ("id", "short_text", "question", "is_other")
    list_filter = ("is_other", "question")
    search_fields = ("text",)

    @staticmethod
    def short_text(obj):
        return (obj.text[:40] + "…") if len(obj.text) > 40 else obj.text
