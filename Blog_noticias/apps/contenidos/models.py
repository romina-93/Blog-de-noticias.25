
from django.db import models
from categorias.models import Categoria
from django.utils import timezone


class Contenido(models.Model):
    creado = models.DateTimeField(
        auto_now_add=True
    )
    modificado = models.DateTimeField(
        auto_now=True
    )
    titulo = models.CharField(max_length=100)
    resumen = models.TextField(blank=True)
    cuerpo = models.TextField()
    autor = models.CharField(max_length=100)
    categoria = models.ForeignKey(Categoria, null = True, on_delete = models.CASCADE)
    imagen = models.ImageField(upload_to='contenidos', blank=True, null=True)
    fecha = models.DateField(default=timezone.now)  # solo fecha
    destacado = models.BooleanField(default=False)  # Para marcar noticias relevantes
    

    def __str__(self):
        return self.titulo
    
    def misComentarios(self):
	    return self.comentario_set.all()

# MIGRACIONES
# PASOS
# 1 - verificar que cambios existen
	# python manage.py makemigrations
# 2 - aplicar los cambios
	# python manage.py migrate