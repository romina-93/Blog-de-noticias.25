from django.shortcuts import render
from contenidos.models import Contenido, Categoria


def home(request):
    # últimas 5 noticias ordenadas por fecha
    noticias_recientes = Contenido.objects.all().order_by('-fecha')[:5]
    noticias_relevantes = Contenido.objects.filter(destacado=True).order_by('-fecha')[:5]

    # todas las categorías
    categorias = Categoria.objects.all()

    # armar lista con categoría + sus noticias
    categorias_con_noticias = []
    for cat in categorias:
        categorias_con_noticias.append({
            "categoria": cat,
            "noticias": Contenido.objects.filter(categoria=cat).order_by('-fecha')[:3]
        })

    return render(request, "home.html", {
        "noticias_recientes": noticias_recientes,
        "noticias_relevantes": noticias_relevantes,
        "categorias_con_noticias": categorias_con_noticias,
    })
