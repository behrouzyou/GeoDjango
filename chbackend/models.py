
from django.contrib.gis.db import models

# Create your models here.

class Category(models.Model):
    category_name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ['category_name']
    def __str__(self):
        return self.category_name
    
class Place(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    place_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    image = models.ImageField(upload_to='place_images/', blank=True, null=True)
    active = models.BooleanField(default=True)
    point_geom = models.PointField(blank=True, null=True)

    
    class Meta:
        verbose_name = 'Place'
        verbose_name_plural = 'Places'
        ordering = ['place_name']
    def __str__(self):
        return self.place_name

class City(models.Model):
    city_name = models.CharField(max_length=100)
    point_geom = models.PointField()

    class Meta:
        verbose_name = 'City'
        verbose_name_plural = 'Cities'
        ordering = ['city_name']
    def __str__(self):
        return self.city_name