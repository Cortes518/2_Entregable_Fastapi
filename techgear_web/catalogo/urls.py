from django.urls import path
from . import views

urlpatterns = [
    path('', views.ver_catalogo, name='ver_catalogo'),
    path('checkout/<str:producto_id>/', views.checkout, name='checkout'),
    path('pedidos/', views.listar_pedidos, name='listar_pedidos'),
    path('pedidos/<str:pedido_id>/', views.confirmacion_pedido, name='confirmacion_pedido'),
]
