from django.contrib import admin

from responses.models import Answer, Response, Student


class AnswerInline(admin.TabularInline):
    model = Answer
    extra = 0
    readonly_fields = ("question", "selected_option", "other_text", "free_text")
    can_delete = False

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Response)
class ResponseAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "created_at")
    list_select_related = ("student",)
    readonly_fields = ("student", "created_at")
    inlines = (AnswerInline,)


class ResponseInline(admin.StackedInline):
    model = Response
    extra = 0
    max_num = 1
    show_change_link = True
    readonly_fields = ("created_at",)

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "full_name", "phone_number", "counsellor_name", "created_at")
    list_filter = ("counsellor_name", "created_at")
    search_fields = ("phone_number", "full_name", "counsellor_name")
    readonly_fields = ("session_token", "created_at")
    inlines = (ResponseInline,)


@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
    list_display = ("id", "response", "question", "selected_option")
    list_select_related = ("response", "question", "selected_option")
