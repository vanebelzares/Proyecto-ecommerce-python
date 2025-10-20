from django.contrib import admin
from .models import Registro, Compra, Producto

@admin.register(Registro)
class RegistroAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'email')
    search_fields = ('nombre', 'apellido', 'email')

@admin.register(Compra)
class ComprasAdmin(admin.ModelAdmin):
    list_display = ('producto', 'direccion', 'email', 'telefono')
    search_fields = ('producto', 'email', 'telefono')

@admin.register(Producto)
class ProductosAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'precio')
    search_fields = ('nombre',)
