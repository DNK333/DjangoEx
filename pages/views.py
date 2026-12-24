from django.shortcuts import get_object_or_404, render
from rest_framework import generics
from rest_framework.serializers import ModelSerializer

from .models import Recipe


def home(request):
    recipes = Recipe.objects.all()
    quick_only = request.GET.get("quick") == "1"
    if quick_only:
        recipes = recipes.filter(cook_time_min__lt=30)

    return render(
        request,
        "pages/recipe_list.html",
        {
            "recipes": recipes,
            "recipe_count": recipes.count(),
            "quick_only": quick_only,
        },
    )


def recipe_detail(request, pk):
    recipe = get_object_or_404(Recipe, pk=pk)
    return render(request, "pages/recipe_detail.html", {"recipe": recipe})


class RecipeSerializer(ModelSerializer):
    class Meta:
        model = Recipe
        fields = ("id", "title", "ingredients", "steps", "cook_time_min", "image")


class RecipeListApi(generics.ListAPIView):
    serializer_class = RecipeSerializer
    queryset = Recipe.objects.all()


class RecipeDetailApi(generics.RetrieveAPIView):
    serializer_class = RecipeSerializer
    queryset = Recipe.objects.all()
