
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('productos/', views.productos, name='productos'),
    path('compras/', views.compras, name='compras'),
    path('clientes/', views.clientes, name='clientes'),
    path('buscar/', views.buscar, name='buscar'),
]