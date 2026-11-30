from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.generics import RetrieveUpdateDestroyAPIView, ListCreateAPIView
from rest_framework.exceptions import ValidationError
from django.db.models import ProtectedError

from apps.categories.api.v1.serializers import CategoryCreateSerializer, CategoryDetailSerializer, CategorySerializer, CategoryUpdateSerializer
from apps.categories.permissions import IsAdminOrReadOnly
from apps.categories.querysets import get_category_queryset

from apps.categories.api.v1.schemas import (
    category_list_schema,
    category_detail_schema,
)

# دریافت لیست دسته‌بندی‌ها و ایجاد دسته‌بندی
@category_list_schema
class CategoryListCreateView(ListCreateAPIView):
    permission_classes = [IsAdminOrReadOnly]
    
    filter_backends = [
        SearchFilter,
        OrderingFilter,
    ]

    search_fields = ["title"]

    ordering_fields = ["title", "created_at"]

    ordering = ["-created_at"]
    
    def get_serializer_class(self):
        if self.request.method == "POST":
            return CategoryCreateSerializer

        return CategorySerializer

    def get_queryset(self):
        parent = self.request.query_params.get("parent")

        return get_category_queryset(
            user=self.request.user,
            parent=parent,
        )


# دریافت جزئیات دسته‌بندی و ویرایش دسته‌بندی و حذف دسته‌بندی
@category_detail_schema
class CategoryDetailView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAdminOrReadOnly]

    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return CategoryUpdateSerializer

        return CategoryDetailSerializer

    def get_queryset(self):
        return get_category_queryset(
            user=self.request.user,
            with_relations=True,
        )

    def perform_destroy(self, instance):
        try:
            instance.delete()
        except ProtectedError:
            raise ValidationError({
                "detail": (
                    "این دسته‌بندی دارای زیرمجموعه یا وابستگی است "
                    "و امکان حذف آن وجود ندارد."
                )
            })
