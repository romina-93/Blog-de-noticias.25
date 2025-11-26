
from django.urls import path
from . import views

# INDICO COMO SE LLAMA LA APP
app_name= "contacto"

urlpatterns = [
    path('Contacto/', views.contacto_view, name = 'path_contacto'),
]