
from django.urls import path
from . import views

# INDICO COMO SE LLAMA LA APP
app_name= "contenidos"

urlpatterns = [
    path('Listar/', views.Listar_contenidos, name = 'path_listar_contenidos'),
    #path("Detalle/<int:pk>", views.Detalle_contenido, name= "path_detalle_contenido"),
    path("Detalle/<int:pk>", views.Detalle_Contenido_Clase.as_view(), name= "path_detalle_contenidos"),
    path('Crear/',views.Crear_contenidos.as_view(),name = 'path_crear_contenidos'),
    path('Modificar/<int:pk>',views.Modificar_contenido.as_view(),name='path_modificar_contenidos'),
    path('Elimar/<int:pk>',views.Borrar_contenido.as_view(),name = 'path_borrar_contenidos'),
    path('<int:pk>/', views.Detalle_contenido, name="path_detalle_contenidos"),



# FILTRO POR CATEGORIAS
    path("Filtrar/<int:pk>", views.Filtrar_Categoria, name="path_filtro_categorias"),
]