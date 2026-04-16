from uuid import UUID

from django.conf import settings
from django.db import transaction
from rest_framework import serializers

from questionnaire.models import Option, Question, QuestionKind
from responses.models import Answer, Response, Student
from responses.validators import normalize_and_validate_phone

CHOICE_OPTION_COUNT = 5


class StudentStartSerializer(serializers.Serializer):
    full_name = serializers.CharField(max_length=255)
    phone_number = serializers.CharField(max_length=32)
    counsellor_name = serializers.CharField(max_length=255)

    def validate_phone_number(self, value):
        return normalize_and_validate_phone(value)

    def create(self, validated_data):
        return Student.objects.create(**validated_data)


class AnswerItemSerializer(serializers.Serializer):
    question_id = serializers.IntegerField()
    option_id = serializers.IntegerField(required=False, allow_null=True)
    other_text = serializers.CharField(required=False, allow_blank=True, default="")
    text = serializers.CharField(required=False, allow_blank=True, default="")

    def validate(self, attrs):
        qid = attrs["question_id"]
        try:
            question = Question.objects.prefetch_related("options").get(pk=qid)
        except Question.DoesNotExist as exc:
            raise serializers.ValidationError(
                {"question_id": "Invalid question."}
            ) from exc

        option_id = attrs.get("option_id")
        raw_text = (attrs.get("text") or "").strip()
        other = (attrs.get("other_text") or "").strip()

        if question.kind == QuestionKind.TEXT:
            if option_id is not None:
                raise serializers.ValidationError(
                    {"option_id": "Must not be set for free-text questions."}
                )
            if not raw_text:
                raise serializers.ValidationError(
                    {"text": "This field is required for free-text questions."}
                )
            attrs["_question"] = question
            attrs["_mode"] = "text"
            attrs["_free_text"] = raw_text
            return attrs

        # Choice question
        if question.options.count() != CHOICE_OPTION_COUNT:
            raise serializers.ValidationError(
                {
                    "question_id": (
                        "This question is misconfigured (needs exactly "
                        f"{CHOICE_OPTION_COUNT} options)."
                    )
                }
            )
        if option_id is None:
            raise serializers.ValidationError(
                {"option_id": "This field is required for multiple-choice questions."}
            )
        if raw_text:
            raise serializers.ValidationError(
                {"text": "Must not be set for multiple-choice questions."}
            )

        try:
            option = question.options.all().get(pk=option_id)
        except Option.DoesNotExist as exc:
            raise serializers.ValidationError(
                {"option_id": "Invalid option for this question."}
            ) from exc

        if option.is_other and not other:
            raise serializers.ValidationError(
                {
                    "other_text": (
                        'This field is required when the "Other" option is selected.'
                    )
                }
            )
        if not option.is_other:
            other = ""

        attrs["_question"] = question
        attrs["_mode"] = "choice"
        attrs["_option"] = option
        attrs["_other_text"] = other or None
        return attrs


class PublicAnswerSerializer(serializers.ModelSerializer):
    question_text = serializers.CharField(source="question.text", read_only=True)
    kind = serializers.CharField(source="question.kind", read_only=True)
    option_text = serializers.SerializerMethodField()

    class Meta:
        model = Answer
        fields = (
            "question_id",
            "question_text",
            "kind",
            "option_text",
            "other_text",
            "free_text",
        )

    @staticmethod
    def get_option_text(obj):
        if obj.selected_option_id is None:
            return None
        return obj.selected_option.text


class PublicSubmissionSerializer(serializers.ModelSerializer):
    answers = PublicAnswerSerializer(many=True, read_only=True)

    class Meta:
        model = Response
        fields = ("created_at", "answers")


class SubmitResponseSerializer(serializers.Serializer):
    student_id = serializers.IntegerField()
    session_token = serializers.UUIDField(required=False)
    answers = AnswerItemSerializer(many=True)

    def validate(self, attrs):
        student_id = attrs["student_id"]
        token: UUID | None = attrs.get("session_token") or self.context.get("session_token")

        try:
            student = Student.objects.get(pk=student_id)
        except Student.DoesNotExist as exc:
            raise serializers.ValidationError({"student_id": "Student not found."}) from exc

        if settings.REQUIRE_SESSION_TOKEN:
            if token is None:
                raise serializers.ValidationError({"session_token": "Session token is required."})
            if student.session_token != token:
                raise serializers.ValidationError(
                    {"session_token": "Invalid session token for this student."}
                )

        if hasattr(student, "submission"):
            raise serializers.ValidationError(
                {"detail": "A submission already exists for this student."}
            )

        expected_qs = list(Question.objects.order_by("id").values_list("id", flat=True))
        got = [a["question_id"] for a in attrs["answers"]]
        if len(got) != len(set(got)):
            raise serializers.ValidationError(
                {"answers": "Duplicate question responses are not allowed."}
            )
        if sorted(got) != expected_qs:
            raise serializers.ValidationError(
                {"answers": "You must answer every question exactly once."}
            )

        attrs["_student"] = student
        return attrs

    @transaction.atomic
    def create(self, validated_data):
        student: Student = validated_data["_student"]
        response = Response.objects.create(student=student)
        bulk = []
        for item in validated_data["answers"]:
            if item["_mode"] == "text":
                bulk.append(
                    Answer(
                        response=response,
                        question_id=item["question_id"],
                        selected_option=None,
                        other_text=None,
                        free_text=item["_free_text"],
                    )
                )
            else:
                opt: Option = item["_option"]
                bulk.append(
                    Answer(
                        response=response,
                        question_id=item["question_id"],
                        selected_option=opt,
                        other_text=item["_other_text"],
                        free_text=None,
                    )
                )
        Answer.objects.bulk_create(bulk)
        return response
