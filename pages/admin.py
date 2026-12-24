from django.contrib import admin
from .models import Recipe


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ("title", "cook_time_min")
    search_fields = ("title", "ingredients")
    list_filter = ("cook_time_min",)
