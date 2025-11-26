from django.urls import path
from . import views

# INDICO COMO SE LLAMA LA APP
app_name= "categorias"

urlpatterns = [
    path('Categorias/', views.Listar_Categorias, name="path_listar_categorias"),
]