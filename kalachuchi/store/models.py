from django.db import models

class Product(models.Model):
    CATEGORY_CHOICES = [
        ('Clothing', 'Clothing'),
        ('Accessories', 'Accessories'),
        ('Home Decor', 'Home Decor'),
        ('Books', 'Books'),
        ('Others', 'Others'),
    ]
    name = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=8, decimal_places=2)
    image = models.ImageField(upload_to='product_images/', blank=True, null=True)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES, default='Others')
    manufactured_in = models.CharField(max_length=100, blank=True, null=True)
    year_built = models.PositiveIntegerField(blank=True, null=True)

    def __str__(self):
        return self.name