import requests
from django.shortcuts import render, redirect
from django.conf import settings

BASE_API_URL = getattr(settings, 'FASTAPI_BASE_URL', 'http://127.0.0.1:8000')

# ==========================================
# VISTAS DE PRODUCTOS (CRUD)
# ==========================================

def ver_catalogo(request):
    """
    Vista principal del catálogo de productos (READ All).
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
        error_api = "⚠️ No se pudo conectar con el servidor de la API de TechGear. Asegúrate de tener la API encendida."

    contexto = {
        'productos': productos,
        'error_api': error_api,
        'total_productos': len(productos)
    }

    return render(request, 'catalogo.html', contexto)


def crear_producto(request):
    """
    Vista para crear un nuevo producto (CREATE).
    POST envía los datos a FastAPI (POST /productos/).
    """
    error_msg = None

    if request.method == 'POST':
        nombre = request.POST.get('nombre', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        precio_str = request.POST.get('precio', '0')
        stock_str = request.POST.get('stock', '0')
        categoria = request.POST.get('categoria', '').strip()

        try:
            precio = float(precio_str)
            stock = int(stock_str)

            if not nombre:
                raise ValueError("El nombre del producto es obligatorio.")
            if precio <= 0:
                raise ValueError("El precio debe ser un número mayor a 0.")
            if stock < 0:
                raise ValueError("El stock no puede ser negativo.")
            if not categoria:
                raise ValueError("La categoría es obligatoria.")

            payload = {
                "nombre": nombre,
                "descripcion": descripcion if descripcion else None,
                "precio": precio,
                "stock": stock,
                "categoria": categoria
            }

            url_api = f"{BASE_API_URL}/productos/"
            resp = requests.post(url_api, json=payload, timeout=5)

            if resp.status_code == 201:
                return redirect('ver_catalogo')
            else:
                detalle_err = resp.json().get('detail', 'Error al crear el producto')
                error_msg = f"Error API ({resp.status_code}): {detalle_err}"

        except ValueError as ve:
            error_msg = str(ve)
        except requests.exceptions.RequestException:
            error_msg = "No se pudo conectar con la API para registrar el producto."

    contexto = {
        'titulo_form': 'Crear Nuevo Producto',
        'modo_edicion': False,
        'error_msg': error_msg
    }
    return render(request, 'producto_form.html', contexto)


def editar_producto(request, producto_id):
    """
    Vista para actualizar un producto existente (UPDATE).
    PUT envía los datos modificados a FastAPI (PUT /productos/{id}).
    """
    url_producto = f"{BASE_API_URL}/productos/{producto_id}"
    producto = None
    error_msg = None

    try:
        resp = requests.get(url_producto, timeout=5)
        if resp.status_code == 200:
            producto = resp.json()
        else:
            error_msg = "El producto no existe."
    except requests.exceptions.RequestException:
        error_msg = "Error al conectar con la API de TechGear."

    if request.method == 'POST' and producto:
        nombre = request.POST.get('nombre', '').strip()
        descripcion = request.POST.get('descripcion', '').strip()
        precio_str = request.POST.get('precio', '0')
        stock_str = request.POST.get('stock', '0')
        categoria = request.POST.get('categoria', '').strip()

        try:
            precio = float(precio_str)
            stock = int(stock_str)

            if not nombre:
                raise ValueError("El nombre no puede estar vacío.")
            if precio <= 0:
                raise ValueError("El precio debe ser mayor a 0.")
            if stock < 0:
                raise ValueError("El stock no puede ser negativo.")
            if not categoria:
                raise ValueError("La categoría es obligatoria.")

            payload = {
                "nombre": nombre,
                "descripcion": descripcion if descripcion else None,
                "precio": precio,
                "stock": stock,
                "categoria": categoria
            }

            resp_put = requests.put(url_producto, json=payload, timeout=5)

            if resp_put.status_code == 200:
                return redirect('ver_catalogo')
            else:
                detalle_err = resp_put.json().get('detail', 'Error al actualizar')
                error_msg = f"Error API ({resp_put.status_code}): {detalle_err}"

        except ValueError as ve:
            error_msg = str(ve)
        except requests.exceptions.RequestException:
            error_msg = "No se pudo conectar con la API al intentar actualizar."

    contexto = {
        'titulo_form': 'Editar Producto',
        'modo_edicion': True,
        'producto': producto,
        'error_msg': error_msg
    }
    return render(request, 'producto_form.html', contexto)


def eliminar_producto(request, producto_id):
    """
    Vista para eliminar un producto (DELETE).
    DELETE envía la orden a FastAPI (DELETE /productos/{id}).
    """
    if request.method == 'POST':
        url_producto = f"{BASE_API_URL}/productos/{producto_id}"
        try:
            requests.delete(url_producto, timeout=5)
        except requests.exceptions.RequestException:
            pass
    return redirect('ver_catalogo')


# ==========================================
# VISTAS DE PEDIDOS (CRUD)
# ==========================================

def checkout(request, producto_id):
    """
    Vista de Checkout (CREATE Pedido).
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
            error_msg = "Error de conexión con la API al intentar registrar el pedido."

    contexto = {
        'producto': producto,
        'error_msg': error_msg
    }
    return render(request, 'checkout.html', contexto)


def confirmacion_pedido(request, pedido_id):
    """
    Vista de detalle/confirmación de pedido (READ One).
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
        error_msg = "Error al conectar con la API para consultar el pedido."

    contexto = {
        'pedido': pedido,
        'error_msg': error_msg
    }
    return render(request, 'confirmacion.html', contexto)


def listar_pedidos(request):
    """
    Vista para listar todos los pedidos (READ All).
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


def editar_pedido(request, pedido_id):
    """
    Vista para editar un pedido (UPDATE - Cliente o Estado).
    PUT envía los datos modificados a FastAPI (PUT /pedidos/{id}).
    """
    url_pedido = f"{BASE_API_URL}/pedidos/{pedido_id}"
    pedido = None
    error_msg = None

    try:
        resp = requests.get(url_pedido, timeout=5)
        if resp.status_code == 200:
            pedido = resp.json()
        else:
            error_msg = "El pedido no fue encontrado."
    except requests.exceptions.RequestException:
        error_msg = "Error al conectar con la API para consultar el pedido."

    if request.method == 'POST' and pedido:
        cliente = request.POST.get('cliente', '').strip()
        estado = request.POST.get('estado', '').strip()

        try:
            if not cliente:
                raise ValueError("El nombre del cliente no puede estar vacío.")

            payload = {
                "cliente": cliente,
                "estado": estado
            }

            resp_put = requests.put(url_pedido, json=payload, timeout=5)

            if resp_put.status_code == 200:
                return redirect('listar_pedidos')
            else:
                detalle_err = resp_put.json().get('detail', 'Error al actualizar el pedido')
                error_msg = f"Error API ({resp_put.status_code}): {detalle_err}"

        except ValueError as ve:
            error_msg = str(ve)
        except requests.exceptions.RequestException:
            error_msg = "No se pudo conectar con la API para actualizar el pedido."

    contexto = {
        'pedido': pedido,
        'error_msg': error_msg
    }
    return render(request, 'pedido_form.html', contexto)


def eliminar_pedido(request, pedido_id):
    """
    Vista para eliminar / cancelar un pedido (DELETE).
    DELETE envía la instrucción a FastAPI (DELETE /pedidos/{id}).
    """
    if request.method == 'POST':
        url_pedido = f"{BASE_API_URL}/pedidos/{pedido_id}"
        try:
            requests.delete(url_pedido, timeout=5)
        except requests.exceptions.RequestException:
            pass
    return redirect('listar_pedidos')
