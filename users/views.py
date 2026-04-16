from rest_framework import generics
from rest_framework.filters import SearchFilter
from rest_framework.permissions import IsAdminUser, IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView

from responses.models import Response, Student
from users.admin_serializers import (
    AdminResponseListSerializer,
    AdminStudentDetailSerializer,
    AdminStudentListSerializer,
)
from users.serializers import AdminTokenObtainPairSerializer


class AdminLoginView(TokenObtainPairView):
    serializer_class = AdminTokenObtainPairSerializer


class AdminStudentListView(generics.ListAPIView):
    serializer_class = AdminStudentListSerializer
    permission_classes = (IsAuthenticated, IsAdminUser)
    queryset = Student.objects.all().order_by("-created_at")
    filter_backends = (SearchFilter,)
    search_fields = ("phone_number", "full_name", "counsellor_name")

    def get_queryset(self):
        qs = super().get_queryset()
        counsellor = self.request.query_params.get("counsellor_name")
        if counsellor:
            qs = qs.filter(counsellor_name__iexact=counsellor.strip())
        return qs


class AdminStudentDetailView(generics.RetrieveAPIView):
    serializer_class = AdminStudentDetailSerializer
    permission_classes = (IsAuthenticated, IsAdminUser)
    queryset = Student.objects.all()


class AdminResponseListView(generics.ListAPIView):
    serializer_class = AdminResponseListSerializer
    permission_classes = (IsAuthenticated, IsAdminUser)
    queryset = Response.objects.select_related("student").order_by("-created_at")


class AdminResultListView(generics.ListAPIView):
    """Same data as responses: one row per completed questionnaire."""

    serializer_class = AdminResponseListSerializer
    permission_classes = (IsAuthenticated, IsAdminUser)
    queryset = Response.objects.select_related("student").order_by("-created_at")
