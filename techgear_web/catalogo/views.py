import requests
from django.shortcuts import render
from django.conf import settings

def ver_catalogo(request):
    """
    Vista principal del catálogo de productos.
    Consume la API REST de FastAPI (http://127.0.0.1:8000/productos/)
    y pasa los datos a la plantilla HTML de Django.
    """
    url_api = f"{getattr(settings, 'FASTAPI_BASE_URL', 'http://127.0.0.1:8000')}/productos/"
    productos = []
    error_api = None

    try:
        respuesta = requests.get(url_api, timeout=5)
        if respuesta.status_code == 200:
            productos = respuesta.json()
        else:
            error_api = f"Error al comunicarse con la API (Código HTTP {respuesta.status_code})."
    except requests.exceptions.RequestException as e:
        error_api = "⚠️ No se pudo conectar con el servidor de la API de TechGear. Asegúrate de tener la API encendida (uvicorn main:app --reload dentro de techgear_api/)."

    contexto = {
        'productos': productos,
        'error_api': error_api,
        'total_productos': len(productos)
    }

    return render(request, 'catalogo.html', contexto)
