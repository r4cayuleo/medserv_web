from django.db import models
from django.contrib.auth.models import User

class Product(models.Model):
    STATUS_CHOICES = [
        ('OK', 'Disponible'),
        ('LOW', 'Bajo stock'),
        ('OUT', 'Sin stock'),
        ('DIS', 'Descontinuado'),
    ]
    name = models.CharField("Nombre", max_length=120)
    sku = models.CharField("SKU", max_length=50, unique=True)
    category = models.CharField("Categoría", max_length=80, blank=True)
    location = models.CharField("Ubicación", max_length=80, blank=True)
    quantity = models.PositiveIntegerField("Cantidad", default=0)
    min_stock = models.PositiveIntegerField("Stock mínimo", default=0)
    price = models.DecimalField("Precio", max_digits=12, decimal_places=2, default=0)
    status = models.CharField("Estado", max_length=3, choices=STATUS_CHOICES, default='OK')
    image = models.ImageField("Imagen", upload_to='products/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField("Creado", auto_now_add=True)
    updated_at = models.DateTimeField("Actualizado", auto_now=True)
    

    class Meta:
        ordering = ['name']
        permissions = [
        ]

    def __str__(self):
        return f'{self.name} ({self.sku})'
