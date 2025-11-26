from django.shortcuts import render

# Create your views here.

from .models import Categoria

def Listar_Categorias(request):

    categorias = Categoria.objects.all()

    return render(request, "categorias/categorias.html", {"categorias": categorias})