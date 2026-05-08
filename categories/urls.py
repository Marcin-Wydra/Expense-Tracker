from django.urls import path
from .views import DeleteCategory, UpdateCategory, CreateCategory

urlpatterns = [
    path("", CreateCategory.as_view(), name="category"),
    path("<int:pk>/delete/", DeleteCategory.as_view(), name="delete_category"),
    path("<int:pk>/update/", UpdateCategory.as_view(), name="update_category"),
]
