from django.db import models

# Create your models here.

class Fruta(models.Model):
    nombre = models.CharField(max_length=100, verbose_name='Nombre')
    color = models.CharField(max_length=50, verbose_name='Color')
    precio = models.DecimalField(max_digits=10, decimal_places=2, verbose_name='Precio')
    cantidad = models.IntegerField(verbose_name='Cantidad en Stock')
    descripcion = models.TextField(blank=True, null=True, verbose_name='Descripción')
    fecha_registro = models.DateTimeField(auto_now_add=True, verbose_name='Fecha de Registro')
    
    class Meta:
        db_table = 'frutas'
        verbose_name = 'Fruta'
        verbose_name_plural = 'Frutas'
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre
