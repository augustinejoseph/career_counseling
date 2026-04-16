from rest_framework import serializers

from questionnaire.models import Option, Question, QuestionCategory, QuestionKind


class OptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Option
        fields = ("id", "text", "is_other")


class QuestionCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = QuestionCategory
        fields = ("id", "slug", "name")


class QuestionSerializer(serializers.ModelSerializer):
    options = serializers.SerializerMethodField()
    category = QuestionCategorySerializer(read_only=True, allow_null=True)

    class Meta:
        model = Question
        fields = ("id", "text", "category", "kind", "options")

    def get_options(self, obj):
        if obj.kind != QuestionKind.CHOICE:
            return []
        return OptionSerializer(obj.options.all(), many=True).data
