from rest_framework import generics

from questionnaire.models import Question
from questionnaire.serializers import QuestionSerializer


class QuestionListView(generics.ListAPIView):
    queryset = (
        Question.objects.select_related("category")
        .prefetch_related("options")
        .all()
    )
    serializer_class = QuestionSerializer
