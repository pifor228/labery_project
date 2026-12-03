from django.db import models
from django.conf import settings
from django.db.models import Q

class Author(models.Model):
    name = models.CharField("Имя", max_length=100)
    birth_date = models.DateField(
        "Дата рождения", 
        null=True, 
        blank=True
    )
    class Meta:
        ordering = ["name"]
        verbose_name = "Автор"
        verbose_name_plural = "Авторы"

    def __str__(self):
        return self.name