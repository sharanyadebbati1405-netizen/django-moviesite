from django.db import models
from django.core.validators import MaxValueValidator,MinValueValidator
from django.urls import reverse
from django.utils.text import slugify


class Review(models.Model):
    title = models.CharField(max_length=50)
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    actor = models.CharField(max_length=50, null=True)
    actress = models.CharField(max_length=50, null=True)
    review = models.BooleanField(default=False)
    director = models.CharField(max_length=50, null=True)
    genre = models.CharField(max_length=50, null=True)
    year = models.IntegerField(null=True)
    language = models.CharField(max_length=30, null=True)
    slug = models.SlugField(default="", null=False)
    image=models.CharField(max_length=100,null=True,blank=True)
    
    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("detail", kwargs={"slug": self.slug})