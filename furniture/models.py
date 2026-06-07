from django.db import models


class Furniture(models.Model):
    name = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=12, decimal_places=2)
    description = models.TextField()
    image = models.ImageField(upload_to="furniture/")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name