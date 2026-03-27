from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify


# Create your models here.
class Product(models.Model):
    AUDIENCE_CHOICES = [
        ('Men', 'Men'),
        ('Women', 'Women'),
        ('Children', 'Children'),
    ]
    CATEGORY_CHOICES = [
        ('Clothing', 'Clothing'),
        ('Shoes', 'Shoes'),
        ('Accessories', 'Accessories'),
    ]
    CONDITION_CHOICES = [
        ('Fair Condition', 'Fair Condition'),
        ('Good Condition', 'Good Condition'),
        ('Very Good Condition', 'Very Good Condition'),
        ('Never worn', 'Never worn'), ]

    title = models.CharField(max_length=50)
    description = models.TextField()
    slug = models.SlugField(unique=True)
    date = models.DateTimeField(auto_now_add=True)
    image = models.ImageField(null=True)
    price = models.DecimalField(max_digits=5, decimal_places=2, default=10, )
    author = models.ForeignKey(User, on_delete=models.CASCADE, default=None)
    audience = models.CharField(max_length=10, choices=AUDIENCE_CHOICES, default='Men')
    category = models.CharField(max_length=15, choices=CATEGORY_CHOICES, default='Clothing')
    size = models.CharField(max_length=10, null=True)
    condition = models.CharField(max_length=30, choices=CONDITION_CHOICES, default='Never Worn')

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
