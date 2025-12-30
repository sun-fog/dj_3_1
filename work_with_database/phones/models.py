from django.db import models
from django.utils.text import slugify

class Phone(models.Model):
    """Модель каталога телефонов"""
    id = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    price = models.FloatField()
    image = models.ImageField()
    release_date = models.DateField()
    lte_exists = models.BooleanField()
    slug = models.SlugField()

    def save(self, *args, **kwargs):
        """Метод для автоматического заполнения поля slug"""
        self.slug = slugify(self.name)
        super().save(*args, **kwargs)