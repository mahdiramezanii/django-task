from django.urls import path
from apps.categories.api.v1.views import(
    CategoryDetailView,
    CategoryListCreateView
)

urlpatterns = [
    path(
        "", 
        CategoryListCreateView.as_view(), 
        name="category-list-create"
    ),
    path(
        "<int:pk>",
        CategoryDetailView.as_view(),
        name="category-detail"
    ),
]