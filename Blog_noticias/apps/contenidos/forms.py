from django import forms 
from .models import Contenido

class FormularioCrearContenido(forms.ModelForm):

	class Meta:
		model = Contenido
		fields = ('titulo','autor','resumen','categoria','imagen', 'fecha')

class FormularioModificarContenido(forms.ModelForm):

	class Meta:
		model = Contenido
		fields = ('titulo','autor','categoria','imagen','fecha')