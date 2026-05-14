from django.db import models

# Create your models here.

# class Product(models.Model):
#     title = models.CharField(max_length=200)
#     description = models.TextField()
#     price = models.DecimalField(max_digits=10, decimal_places=2)
#     image_url = models.ImageField(max_length=500) # URL to an external image or static path

#     def __str__(self):
#         return self.title
class Product(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    # Switch from URLField to ImageField
    image_url = models.ImageField(max_length=500)

    def __str__(self):
        return self.title