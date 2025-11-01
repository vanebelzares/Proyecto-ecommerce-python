
from django.urls import path
from . import views

urlpatterns = [
    # Nuevas rutas principales
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('pages/', views.pages, name='pages'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('messages/', views.messages_view, name='messages'),
    path('profile/', views.profile_view, name='profile'),
    path('logout/', views.logout_view, name='logout'),
    

    path('productos/lista/', views.ProductoListView.as_view(), name='producto_list'),
    path('productos/detalle/<int:pk>/', views.ProductoDetailView.as_view(), name='producto_detail'),
    path('productos/crear/', views.ProductoCreateView.as_view(), name='producto_create'),
    path('productos/editar/<int:pk>/', views.ProductoUpdateView.as_view(), name='producto_update'),
    path('productos/eliminar/<int:pk>/', views.ProductoDeleteView.as_view(), name='producto_delete'),
    

    path('index/', views.index, name='index'),
    path('productos/', views.productos, name='productos'),
    path('compras/', views.compras, name='compras'),
    path('buscar/', views.buscar, name='buscar')
]