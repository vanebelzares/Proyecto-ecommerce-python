
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.contrib import messages
from django.db.models import Q
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from .models import Registro, Compra, Producto, Message, Profile
from .forms import RegistroForm, CompraForm, ProductoForm, MessageForm, UserUpdateForm, ProfileUpdateForm


# Mixin personalizado para agregar mensajes de éxito
class SuccessMessageMixin(SuccessMessageMixin):
    """
    Mixin personalizado que agrega mensajes de éxito a las vistas CBV
    """
    pass  # El SuccessMessageMixin de Django ya maneja los mensajes automáticamente


# CBV 1: Lista de productos con funcionalidad de búsqueda
class ProductoListView(ListView):
    model = Producto
    template_name = 'ecommerce/producto_list.html'
    context_object_name = 'productos'
    paginate_by = 10
    
    def get_queryset(self):
        queryset = Producto.objects.all()
        query = self.request.GET.get('q')
        if query:
            queryset = queryset.filter(
                Q(nombre__icontains=query) | 
                Q(descripcion__icontains=query)
            )
        return queryset
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query'] = self.request.GET.get('q', '')
        return context


# CBV 2: Vista de detalle de producto con mixin personalizado
class ProductoDetailView(SuccessMessageMixin, DetailView):
    model = Producto
    template_name = 'ecommerce/producto_detail.html'
    context_object_name = 'producto'
    success_message = "Producto visualizado correctamente"


# Vistas CRUD completas para productos
class ProductoCreateView(LoginRequiredMixin, SuccessMessageMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'ecommerce/producto_form.html'
    success_url = reverse_lazy('producto_list')
    success_message = "Producto creado exitosamente"


class ProductoUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'ecommerce/producto_form.html'
    success_url = reverse_lazy('producto_list')
    success_message = "Producto actualizado exitosamente"


class ProductoDeleteView(LoginRequiredMixin, SuccessMessageMixin, DeleteView):
    model = Producto
    template_name = 'ecommerce/producto_confirm_delete.html'
    success_url = reverse_lazy('producto_list')
    success_message = "Producto eliminado exitosamente"

def formulario_registro(request):
    clientes = Registro.save.objects.all()
    return render(request, 'ecommerce/formulario_registro.html', {'clientes': clientes})


def home(request):
    return render(request, 'ecommerce/home.html')

def about(request):
    return render(request, 'ecommerce/about.html')

def pages(request):
    return render(request, 'ecommerce/pages.html')

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Bienvenido {username}!')
                return redirect('home')
        else:
            messages.error(request, 'Usuario o contraseña incorrectos.')
    else:
        form = AuthenticationForm()
    return render(request, 'ecommerce/login.html', {'form': form})

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Cuenta creada para {username}!')
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Error al crear la cuenta. Verifica los datos.')
    else:
        form = UserCreationForm()
    return render(request, 'ecommerce/signup.html', {'form': form})

@login_required
def messages_view(request):
    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.usuario = request.user
            message.save()
            messages.success(request, 'Mensaje enviado correctamente.')
            return redirect('messages')
    else:
        form = MessageForm()
    return render(request, 'ecommerce/messages.html', {'form': form})

@login_required
@login_required
def profile_view(request):
    # Crear perfil si no existe
    profile, created = Profile.objects.get_or_create(user=request.user)
    
    if request.method == 'POST':
        u_form = UserUpdateForm(request.POST, instance=request.user)
        p_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)
        
        if u_form.is_valid() and p_form.is_valid():
            u_form.save()
            p_form.save()
            messages.success(request, 'Tu perfil ha sido actualizado exitosamente.')
            return redirect('profile')
    else:
        u_form = UserUpdateForm(instance=request.user)
        p_form = ProfileUpdateForm(instance=profile)
    
    context = {
        'u_form': u_form,
        'p_form': p_form
    }
    
    return render(request, 'ecommerce/profile.html', context)

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, 'Has cerrado sesión exitosamente.')
    return redirect('home')

def buscar(request):
    q = request.GET.get('q', '')
    productos = []
    total = 0
    
    if q:
        productos = Producto.objects.filter(nombre__icontains=q)
    else:
        productos = Producto.objects.all()
    
    total = productos.count()
    
    return render(request, 'ecommerce/buscar.html', {
        'productos': productos,
        'q': q,
        'total': total
    })

def index(request):
    return redirect('home')

def productos(request):
    if request.method == 'POST':
        form = ProductoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Producto guardado correctamente.')
            return redirect('productos')
    else:
        form = ProductoForm()
    return render(request, 'ecommerce/productos.html', {'form': form})

def compras(request):
    if request.method == 'POST':
        form = CompraForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Compra registrada correctamente.')
            return redirect('compras')
    else:
        form = CompraForm()
    return render(request, 'ecommerce/compras.html', {'form': form})

def registro(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente registrado correctamente.')
            return redirect('registro')
    else:
        form = RegistroForm()
    return render(request, 'ecommerce/registro.html', {'form': form})
