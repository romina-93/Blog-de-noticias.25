from django.db.models import Q
from django.shortcuts import render
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy

from .forms import FormularioCrearContenido, FormularioModificarContenido
from categorias.models import Categoria

from .models import Contenido


#DECORADOR PARA UNA VBF QUE CONTROLA SI EL USUARIO ESTA LOGUEADO
from django.contrib.auth.decorators import login_required

#MIXINS PARA UNA VBC QUE CONTROLA SI EL USUARIO ESTA LOGUEADO
from django.contrib.auth.mixins import LoginRequiredMixin

#Decorador para una VBF para controlar si el usuario es staff
from django.contrib.admin.views.decorators import staff_member_required

#MIXIN PARAUNA VBC PARA CONTROLAR EL TIPO DE USUARIO (lo usamos para ver si es staff)
from django.contrib.auth.mixins import UserPassesTestMixin


# Vista para el Home
def home(request):
    query = request.GET.get("q")  # lo que escribe el usuario en el buscador
    resultados = None  # 👈 variable extra

    if query:
        # Buscar en TODO el contenido (titulo, resumen y texto)
        resultados = Contenido.objects.filter(
            Q(titulo__icontains=query) |
            Q(categoria__nombre__icontains=query) |
            Q(cuerpo__icontains=query)  # si tu modelo tiene este campo
        ).order_by('-fecha')

        # Si estás mostrando secciones aparte, podés dejar vacías las listas de recientes/relevantes
        noticias_recientes = resultados
        noticias_relevantes = resultados.filter(destacado=True)
    else:
        # Sin búsqueda → mostrar normales
        noticias_recientes = Contenido.objects.all().order_by('-fecha')[:5]
        noticias_relevantes = Contenido.objects.filter(destacado=True).order_by('-fecha')[:5]

    return render(request, "home.html", {
        "resultados": resultados,
        "noticias_recientes": noticias_recientes,
        "noticias_relevantes": noticias_relevantes,
        "query": query,
    })

# VISTA BASADA EN FUNCIONES
#@login_required
#@staff_member_required
def Listar_contenidos(request):
    valor_a_ordenar = request.GET.get('orden', None)

    if valor_a_ordenar == 'asc':
          recientes = Contenido.objects.all().order_by('fecha')
    elif valor_a_ordenar == 'desc':
          recientes = Contenido.objects.all().order_by('-fecha')
    else:
         recientes = Contenido.objects.all().order_by('-fecha')  # por defecto

    categoria_bd = Categoria.objects.all()

    return render(
        request,
        'contenidos/listar.html',
        {'contenidos': recientes, 'categorias': categoria_bd})

# VISTA BASADA EN FUNCIONES

def Detalle_contenido(request, pk):

    c = Contenido.objects.get(pk = pk)

    return render(request, "contenidos/detalle.html", {'contenido':c})

# VISTA BASADA EN clases
class Detalle_Contenido_Clase(DeleteView):
    template_name = "contenidos/detalle.html"
    model = Contenido
    context_object_name = 'contenido'

class Crear_contenidos(LoginRequiredMixin,UserPassesTestMixin,CreateView):
	model = Contenido
	template_name = 'contenidos/crear.html'
	form_class = FormularioCrearContenido
	success_url = reverse_lazy('contenidos:path_listar_contenidos')

	def test_func(self):
		if self.request.user.is_staff:
			return True
		else:
			return False

class Modificar_contenido(UpdateView):
	model = Contenido
	template_name = 'contenidos/modificar.html'
	form_class = FormularioModificarContenido
	success_url = reverse_lazy('contenidos:path_listar_contenidos')

class Borrar_contenido(DeleteView):
	model = Contenido
	success_url = reverse_lazy('contenidos:path_listar_contenidos')
	

def Filtrar_Categoria(request, pk):
	categoria_filtrado = Categoria.objects.get(pk = pk)
	contenidos_filtrados = Contenido.objects.filter(categoria=categoria_filtrado)
	return render(request, "contenidos/filtrados.html", {"contenidos": contenidos_filtrados,
													 "nombre_categoria": categoria_filtrado.nombre})