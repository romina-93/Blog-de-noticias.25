from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, HttpResponseRedirect
from .models import Comentario
from contenidos.models import Contenido
from django.urls import reverse_lazy
from django.views.generic.edit import UpdateView, DeleteView

def Comentar(request, pk):
	con = Contenido.objects.get(pk = pk)
	usuario = request.user
	com = request.POST.get('comentario',None)

	Comentario.objects.create(texto=com, contenido=con, usuario=usuario)

	return HttpResponseRedirect(reverse_lazy('contenidos:path_detalle_contenidos', kwargs={'pk':pk}))

class Eliminar(DeleteView):
	model = Comentario
	def get_success_url(self):
		return reverse_lazy('contenidos:path_detalle_contenidos', kwargs={'pk':self.object.contenido.pk})