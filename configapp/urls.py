from django.urls import path
from .views import category_create, category_list

urlpatterns = [
    path("categories/", category_list, name="category-list"),
    path("categories/create/", category_create, name="category-create"),
]
