
from django.contrib import admin
from django.urls import path, include
from django.conf.urls.static import static
from django.conf import settings 
from django.contrib.auth import views as auth
from . import views
from contenidos import views as contenido_views



urlpatterns = [
    path('admin/', admin.site.urls),
    # 1° parametro, la url
    # 2° parametro, que vista se ejecuta
    # 3° parametro, el nombre de este path
    path('', contenido_views.home, name='home'),
    path('', views.home, name = 'path_home'),
    

    # INCLUIR LAS APPS
    path("Contenidos/", include("contenidos.urls")),
    path('Categorias/',include('categorias.urls')),
    path('Usuarios/',include('usuarios.urls')),
    path('Comentarios/',include('comentarios.urls')),
    path('Contanto/',include('contacto.urls')),
    path("nosotros/", include("nosotros.urls")),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
