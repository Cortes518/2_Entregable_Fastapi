from django.urls import path
from . import views

urlpatterns = [
    # Rutas del CRUD de Productos
    path('', views.ver_catalogo, name='ver_catalogo'),
    path('productos/nuevo/', views.crear_producto, name='crear_producto'),
    path('productos/<str:producto_id>/editar/', views.editar_producto, name='editar_producto'),
    path('productos/<str:producto_id>/eliminar/', views.eliminar_producto, name='eliminar_producto'),

    # Rutas del CRUD de Pedidos
    path('checkout/<str:producto_id>/', views.checkout, name='checkout'),
    path('pedidos/', views.listar_pedidos, name='listar_pedidos'),
    path('pedidos/<str:pedido_id>/', views.confirmacion_pedido, name='confirmacion_pedido'),
    path('pedidos/<str:pedido_id>/editar/', views.editar_pedido, name='editar_pedido'),
    path('pedidos/<str:pedido_id>/eliminar/', views.eliminar_pedido, name='eliminar_pedido'),
]
