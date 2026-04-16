from django.contrib import admin
from django.urls import path

from questionnaire.views import QuestionListView
from responses.views import StudentResultView, StudentStartView, SubmitResponsesView
from users.views import (
    AdminLoginView,
    AdminResponseListView,
    AdminResultListView,
    AdminStudentDetailView,
    AdminStudentListView,
)

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/students/start", StudentStartView.as_view()),
    path("api/questions", QuestionListView.as_view()),
    path("api/responses/submit", SubmitResponsesView.as_view()),
    path("api/results/<int:student_id>", StudentResultView.as_view()),
    path("api/admin/login", AdminLoginView.as_view()),
    path("api/admin/students", AdminStudentListView.as_view()),
    path("api/admin/students/<int:pk>", AdminStudentDetailView.as_view()),
    path("api/admin/responses", AdminResponseListView.as_view()),
    path("api/admin/results", AdminResultListView.as_view()),
]
