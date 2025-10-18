from django.shortcuts import render
from .models import Producto, Categoria

def inicio(request):
    return render(
        request,
        "miApp/index.html",
        {"productos": Producto.objects.all(),
         "categorias": Categoria.objects.all()}
    )

def por_categoria(request, id):
    categoria = Categoria.objects.get(id=id)
    return render(
        request,
        "miApp/categoria.html",
        {"categoria": categoria,
         "productos": Producto.objects.filter(categoria=categoria),
         "categorias": Categoria.objects.all()}
    )

def detalle_producto(request, id):
    producto = Producto.objects.get(id=id)
    return render(
        request,
        "miApp/detalle.html",
        {"producto": producto,
         "categorias": Categoria.objects.all()}
    )