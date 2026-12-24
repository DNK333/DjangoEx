from django.db import models


class Recipe(models.Model):
    title = models.CharField("Название", max_length=200)
    ingredients = models.TextField("Ингредиенты")
    steps = models.TextField("Шаги приготовления")
    cook_time_min = models.PositiveIntegerField("Время приготовления, мин")
    image = models.ImageField("Изображение", upload_to="recipes/", blank=True, null=True)

    class Meta:
        ordering = ["title"]
        verbose_name = "рецепт"
        verbose_name_plural = "рецепты"

    def __str__(self):
        return self.title
