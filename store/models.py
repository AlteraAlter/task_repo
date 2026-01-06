from django.db import models

# Create your models here.
class Furniture(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    category = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} - {self.price}"
    
class Order(models.Model):
    email = models.EmailField()
    created_at = models.DateTimeField(auto_now_add=True)
    items = models.ManyToManyField(Furniture)

    @property
    def total_price(self):
        return sum([item.price for item in self.items.all()])
    
    def __str__(self):
        return f"{self.email} - {self.total_price}"