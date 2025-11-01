from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Registro, Compra, Producto, Message, Profile

@admin.register(Registro)
class RegistroAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'apellido', 'email', 'acciones')
    search_fields = ('nombre', 'apellido', 'email')
    list_filter = ('nombre', 'apellido')
    list_per_page = 20
    ordering = ('id',)
    
    def acciones(self, obj):
        return format_html(
            '<a class="button" href="{}">Editar</a>&nbsp;'
            '<a class="button" href="{}" onclick="return confirm(\'¿Estás seguro de eliminar este registro?\')">Eliminar</a>',
            reverse('admin:ecommerce_registro_change', args=[obj.pk]),
            reverse('admin:ecommerce_registro_delete', args=[obj.pk])
        )
    acciones.short_description = 'Acciones'
    acciones.allow_tags = True

@admin.register(Compra)
class ComprasAdmin(admin.ModelAdmin):
    list_display = ('id', 'producto', 'direccion', 'email', 'telefono', 'acciones')
    search_fields = ('producto', 'email', 'telefono', 'direccion')
    list_filter = ('producto',)
    list_per_page = 20
    ordering = ('id',)
    
    def acciones(self, obj):
        return format_html(
            '<a class="button" href="{}">Editar</a>&nbsp;'
            '<a class="button" href="{}" onclick="return confirm(\'¿Estás seguro de eliminar esta compra?\')">Eliminar</a>',
            reverse('admin:ecommerce_compra_change', args=[obj.pk]),
            reverse('admin:ecommerce_compra_delete', args=[obj.pk])
        )
    acciones.short_description = 'Acciones'
    acciones.allow_tags = True

@admin.register(Producto)
class ProductosAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'precio', 'acciones')
    search_fields = ('nombre',)
    list_filter = ('precio',)
    list_per_page = 20
    ordering = ('id',)
    
    def acciones(self, obj):
        return format_html(
            '<a class="button" href="{}">Editar</a>&nbsp;'
            '<a class="button" href="{}" onclick="return confirm(\'¿Estás seguro de eliminar este producto?\')">Eliminar</a>',
            reverse('admin:ecommerce_producto_change', args=[obj.pk]),
            reverse('admin:ecommerce_producto_delete', args=[obj.pk])
        )
    acciones.short_description = 'Acciones'
    acciones.allow_tags = True

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('id', 'asunto', 'usuario', 'fecha_creacion', 'leido')
    search_fields = ('asunto', 'contenido', 'usuario__username')
    list_filter = ('leido', 'fecha_creacion', 'usuario')
    list_per_page = 20
    ordering = ('-fecha_creacion',)
    readonly_fields = ('fecha_creacion',)
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('usuario')

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'telefono', 'imagen_preview')
    search_fields = ('user__username', 'user__email', 'telefono')
    list_filter = ('user__date_joined',)
    list_per_page = 20
    ordering = ('user__username',)
    
    def imagen_preview(self, obj):
        if obj.imagen:
            return format_html('<img src="{}" style="width: 50px; height: 50px; border-radius: 50%; object-fit: cover;" />', obj.imagen.url)
        return "Sin imagen"
    imagen_preview.short_description = "Vista previa"
    
    def get_queryset(self, request):
        return super().get_queryset(request).select_related('user')
