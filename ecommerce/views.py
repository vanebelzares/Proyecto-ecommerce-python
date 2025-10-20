
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from .models import Registro, Compra, Producto
from .forms import RegistroForm, CompraForm, ProductoForm

def formulario_registro(request):
    clientes = Registro.save.objects.all()
    return render(request, 'ecommerce/formulario_registro.html', {'clientes': clientes})


def index(request):
    return render(request, 'ecommerce/index.html')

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

def clientes(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cliente registrado correctamente.')
            return redirect('clientes')
    else:
        form = RegistroForm()
    return render(request, 'ecommerce/clientes.html', {'form': form})

def buscar(request):
    q = request.GET.get('q', '').strip()
    productos = Producto.objects.all()
    if q:
        productos = Producto.objects.filter(nombre__icontains=q)
    context = {
        'q': q,
        'productos': productos,
        'total': productos.count(),
    }
    return render(request, 'ecommerce/buscar.html', context)
