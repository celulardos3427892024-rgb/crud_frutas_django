from django.contrib import admin
from .models import Fruta

# Register your models here.

@admin.register(Fruta)
class FrutaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'color', 'precio', 'cantidad', 'fecha_registro')
    search_fields = ('nombre', 'color')
    list_filter = ('color', 'fecha_registro')
    ordering = ('nombre',)
