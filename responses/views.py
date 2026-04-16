from uuid import UUID

from django.conf import settings
from django.core.exceptions import ObjectDoesNotExist
from django.db.models import Prefetch
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView

from responses.models import Answer, Student
from responses.serializers import (
    PublicSubmissionSerializer,
    StudentStartSerializer,
    SubmitResponseSerializer,
)


class StudentStartView(APIView):
    def post(self, request):
        ser = StudentStartSerializer(data=request.data)
        ser.is_valid(raise_exception=True)
        student = ser.save()
        return Response(
            {
                "student_id": student.pk,
                "session_token": str(student.session_token),
            },
            status=status.HTTP_201_CREATED,
        )


class SubmitResponsesView(APIView):
    def post(self, request):
        token_header = request.headers.get("X-Session-Token")
        context = {}
        if token_header:
            try:
                context["session_token"] = UUID(str(token_header).strip())
            except ValueError:
                return Response(
                    {"detail": "Invalid session token."},
                    status=status.HTTP_401_UNAUTHORIZED,
                )

        ser = SubmitResponseSerializer(data=request.data, context=context)
        ser.is_valid(raise_exception=True)
        submission = ser.save()
        return Response(
            {
                "student_id": submission.student_id,
                "submitted_at": submission.created_at,
            },
            status=status.HTTP_201_CREATED,
        )


class StudentResultView(APIView):
    def get(self, request, student_id: int):
        token = None
        if settings.REQUIRE_SESSION_TOKEN:
            token_header = request.headers.get("X-Session-Token")
            if not token_header:
                return Response(
                    {"detail": "Missing X-Session-Token header."},
                    status=status.HTTP_401_UNAUTHORIZED,
                )
            try:
                token = UUID(str(token_header).strip())
            except ValueError:
                return Response(
                    {"detail": "Invalid session token."},
                    status=status.HTTP_401_UNAUTHORIZED,
                )

        try:
            student = Student.objects.get(pk=student_id)
        except Student.DoesNotExist:
            return Response({"detail": "Not found."}, status=status.HTTP_404_NOT_FOUND)

        if settings.REQUIRE_SESSION_TOKEN and student.session_token != token:
            return Response(
                {"detail": "Invalid session token for this student."},
                status=status.HTTP_403_FORBIDDEN,
            )

        try:
            submission = student.submission
        except ObjectDoesNotExist:
            return Response(
                {"detail": "No submission yet."},
                status=status.HTTP_404_NOT_FOUND,
            )

        submission = (
            type(submission)
            .objects.filter(pk=submission.pk)
            .prefetch_related(
                Prefetch(
                    "answers",
                    queryset=Answer.objects.select_related(
                        "question",
                        "selected_option",
                    ).order_by("question_id"),
                ),
            )
            .first()
        )
        return Response(PublicSubmissionSerializer(submission).data)
