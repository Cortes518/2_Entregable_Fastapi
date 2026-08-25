from django.urls import path
from . import views

urlpatterns = [
    path('', views.ver_catalogo, name='ver_catalogo'),
]
