from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User
from contenidos.models import Contenido 

class Comentario(models.Model):
	creado = models.DateTimeField(
		auto_now_add=True
	)
	modificado = models.DateTimeField(
		auto_now=True
	)
	texto = models.TextField()
	usuario = models.ForeignKey(User, on_delete=models.CASCADE)
	contenido = models.ForeignKey(Contenido, on_delete=models.CASCADE)

	def __str__(self):
		return self.texto