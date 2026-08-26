import requests
from django.shortcuts import render, redirect
from django.conf import settings

BASE_API_URL = getattr(settings, 'FASTAPI_BASE_URL', 'http://127.0.0.1:8000')

def ver_catalogo(request):
    """
    Vista principal del catálogo de productos.
    Consume la API REST de FastAPI (GET /productos/)
    y pasa los datos a la plantilla HTML de Django.
    """
    url_api = f"{BASE_API_URL}/productos/"
    productos = []
    error_api = None

    try:
        respuesta = requests.get(url_api, timeout=5)
        if respuesta.status_code == 200:
            productos = respuesta.json()
        else:
            error_api = f"Error al comunicarse con la API (Código HTTP {respuesta.status_code})."
    except requests.exceptions.RequestException:
        error_api = "⚠️ No se pudo conectar con el servidor de la API de TechGear. Asegúrate de tener la API encendida (uvicorn main:app --reload dentro de techgear_api/)."

    contexto = {
        'productos': productos,
        'error_api': error_api,
        'total_productos': len(productos)
    }

    return render(request, 'catalogo.html', contexto)


def checkout(request, producto_id):
    """
    Vista de Checkout para procesar la compra de un producto.
    GET: Obtiene los detalles del producto desde FastAPI y muestra el formulario.
    POST: Captura cliente y cantidad, y envía la orden a FastAPI (POST /pedidos/).
    """
    url_producto = f"{BASE_API_URL}/productos/{producto_id}"
    producto = None
    error_msg = None

    try:
        resp_prod = requests.get(url_producto, timeout=5)
        if resp_prod.status_code == 200:
            producto = resp_prod.json()
        else:
            error_msg = "El producto seleccionado no existe o no se encuentra disponible."
    except requests.exceptions.RequestException:
        error_msg = "No se pudo conectar con el servidor de la API de TechGear."

    if request.method == 'POST' and producto:
        cliente = request.POST.get('cliente', '').strip()
        cantidad_str = request.POST.get('cantidad', '1')

        try:
            cantidad = int(cantidad_str)
            if cantidad <= 0:
                raise ValueError("La cantidad debe ser mayor a 0.")
            if cantidad > producto.get('stock', 0):
                raise ValueError(f"La cantidad solicitada supera el stock disponible ({producto.get('stock', 0)} unidades).")
            if not cliente:
                raise ValueError("Por favor ingresa el nombre del cliente.")
            
            # Construir payload para PedidoCreate de FastAPI
            payload = {
                "cliente": cliente,
                "productos": [
                    {
                        "producto_id": producto_id,
                        "cantidad": cantidad,
                        "precio_unitario": float(producto['precio'])
                    }
                ]
            }

            url_pedidos = f"{BASE_API_URL}/pedidos/"
            resp_pedido = requests.post(url_pedidos, json=payload, timeout=5)

            if resp_pedido.status_code == 201:
                pedido_creado = resp_pedido.json()
                return redirect('confirmacion_pedido', pedido_id=pedido_creado['id'])
            else:
                detalle_err = resp_pedido.json().get('detail', 'Error al procesar el pedido')
                error_msg = f"La API devolvió un error ({resp_pedido.status_code}): {detalle_err}"

        except ValueError as ve:
            error_msg = str(ve)
        except requests.exceptions.RequestException:
            error_msg = "Error de conexión con la API de FastAPI al intentar registrar el pedido."

    contexto = {
        'producto': producto,
        'error_msg': error_msg
    }
    return render(request, 'checkout.html', contexto)


def confirmacion_pedido(request, pedido_id):
    """
    Vista de confirmación de pedido.
    Obtiene los detalles del pedido creado en MongoDB a través de FastAPI.
    """
    url_pedido = f"{BASE_API_URL}/pedidos/{pedido_id}"
    pedido = None
    error_msg = None

    try:
        resp = requests.get(url_pedido, timeout=5)
        if resp.status_code == 200:
            pedido = resp.json()
        else:
            error_msg = "Pedido no encontrado."
    except requests.exceptions.RequestException:
        error_msg = "Error al conectar con la API para consultar la información del pedido."

    contexto = {
        'pedido': pedido,
        'error_msg': error_msg
    }
    return render(request, 'confirmacion.html', contexto)


def listar_pedidos(request):
    """
    Vista para listar todos los pedidos registrados en MongoDB.
    """
    url_pedidos = f"{BASE_API_URL}/pedidos/"
    pedidos = []
    error_api = None

    try:
        resp = requests.get(url_pedidos, timeout=5)
        if resp.status_code == 200:
            pedidos = resp.json()
        else:
            error_api = f"Error al consultar pedidos (Código HTTP {resp.status_code})."
    except requests.exceptions.RequestException:
        error_api = "⚠️ No se pudo conectar con la API de TechGear para obtener el historial de pedidos."

    contexto = {
        'pedidos': pedidos,
        'error_api': error_api,
        'total_pedidos': len(pedidos)
    }
    return render(request, 'pedidos.html', contexto)
