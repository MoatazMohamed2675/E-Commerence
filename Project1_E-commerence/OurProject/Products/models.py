from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField()
    available = models.BooleanField(default=True)
    size = models.CharField(max_length=50, default='M')
    color = models.CharField(max_length=50, default='Black')
    category = models.CharField(max_length=100, default='General')
    status = models.CharField(max_length=50, default='In Stock')
    photo = models.ImageField(upload_to='products/', null=True, blank=True)
    type = models.CharField(max_length=50, default='Pants')
    date_added = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name