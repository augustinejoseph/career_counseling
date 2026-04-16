from django.core.exceptions import ObjectDoesNotExist
from rest_framework import serializers

from responses.models import Answer, Response, Student


class AdminStudentListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = (
            "id",
            "full_name",
            "phone_number",
            "counsellor_name",
            "created_at",
        )


class AdminAnswerSerializer(serializers.ModelSerializer):
    question_text = serializers.CharField(source="question.text", read_only=True)
    kind = serializers.CharField(source="question.kind", read_only=True)
    option_text = serializers.SerializerMethodField()

    class Meta:
        model = Answer
        fields = (
            "id",
            "question_id",
            "question_text",
            "kind",
            "selected_option_id",
            "option_text",
            "other_text",
            "free_text",
        )

    @staticmethod
    def get_option_text(obj):
        if obj.selected_option_id is None:
            return None
        return obj.selected_option.text


class AdminResponseSerializer(serializers.ModelSerializer):
    answers = AdminAnswerSerializer(many=True, read_only=True)

    class Meta:
        model = Response
        fields = ("id", "created_at", "answers")


class AdminStudentDetailSerializer(serializers.ModelSerializer):
    submission = serializers.SerializerMethodField()

    class Meta:
        model = Student
        fields = (
            "id",
            "full_name",
            "phone_number",
            "counsellor_name",
            "session_token",
            "created_at",
            "submission",
        )

    def get_submission(self, obj):
        try:
            sub = obj.submission
        except ObjectDoesNotExist:
            return None
        sub = (
            type(sub)
            .objects.filter(pk=sub.pk)
            .prefetch_related(
                "answers__question",
                "answers__selected_option",
            )
            .first()
        )
        return AdminResponseSerializer(sub).data


class AdminResponseListSerializer(serializers.ModelSerializer):
    student = AdminStudentListSerializer(read_only=True)

    class Meta:
        model = Response
        fields = ("id", "created_at", "student")
