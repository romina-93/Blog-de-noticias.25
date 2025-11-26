
from django.urls import path
from . import views

# INDICO COMO SE LLAMA LA APP
app_name= "nosotros"

urlpatterns = [
    path('nosotros', views.sobre_nosotros, name = 'path_nosotros'),
]