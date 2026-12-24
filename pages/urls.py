from django.urls import path
from .views import RecipeDetailApi, RecipeListApi, home, recipe_detail

urlpatterns = [
    path("", home, name="home"),
    path("recipes/<int:pk>/", recipe_detail, name="recipe_detail"),
    path("api/recipes/", RecipeListApi.as_view(), name="recipe_api_list"),
    path("api/recipes/<int:pk>/", RecipeDetailApi.as_view(), name="recipe_api_detail"),
]