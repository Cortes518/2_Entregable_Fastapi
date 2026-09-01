# 🛒 TechGear - Sistema de Tienda Online

Plataforma de comercio electrónico con arquitectura desacoplada basada en microservicios, compuesta por una **API REST asíncrona en FastAPI** conectada a **MongoDB** y una **interfaz web en Django** para la visualización y consumo de productos.

---

## 🌐 Enlaces de Despliegue en Producción

| Componente | Servicio | URL de Producción |
| :--- | :--- | :--- |
| **Frontend Web (Django)** | **Vercel** | [https://2-entregable-fastapi-jqs4dyzzv-equipo-dinamita2.vercel.app](https://2-entregable-fastapi-jqs4dyzzv-equipo-dinamita2.vercel.app) |
| **Backend API (FastAPI)** | **Render** | [https://two-entregable-fastapi.onrender.com](https://two-entregable-fastapi.onrender.com) |
| **Documentación Swagger UI** | **Render** | [https://two-entregable-fastapi.onrender.com/docs](https://two-entregable-fastapi.onrender.com/docs) |

---

## 📁 Arquitectura de Carpetas

El proyecto está claramente dividido en dos directorios principales e independientes:

```text
MongoDB/
├── techgear_api/              # 🚀 Backend: API REST con FastAPI y MongoDB
│   ├── schemas/               # Modelos y esquemas de validación (Pydantic)
│   │   ├── __init__.py
│   │   ├── pedido.py          # Esquemas para creación y respuesta de Pedidos
│   │   └── producto.py        # Esquemas para CRUD de Productos
│   ├── .env.example           # Plantilla de variables de entorno para la API
│   ├── database.py            # Configuración y conexión asíncrona a MongoDB (Motor)
│   ├── main.py                # Endpoints y lógica principal de la API
│   └── requirements.txt       # Dependencias de Python para FastAPI
│
├── techgear_web/              # 🌐 Frontend: Aplicación Web con Django
│   ├── catalogo/              # App de Django encargada de consumir la API y renderizar vistas
│   │   ├── templates/         # Plantillas HTML con Bootstrap 5
│   │   │   ├── base.html      # Layout base y navegación
│   │   │   ├── catalogo.html  # Vista del catálogo de productos
│   │   │   ├── checkout.html  # Formulario de Checkout y captura de datos (Clase 5)
│   │   │   ├── confirmacion.html # Pantalla de confirmación de pedido
│   │   │   └── pedidos.html   # Historial de pedidos registrados
│   │   ├── apps.py
│   │   ├── urls.py            # Rutas internas de la app (/checkout/, /pedidos/, etc.)
│   │   └── views.py           # Vistas (ver_catalogo, checkout, confirmacion_pedido, listar_pedidos)
│   ├── config/                # Configuración global del proyecto Django (settings, urls, wsgi)
│   │   ├── settings.py
│   │   ├── urls.py
│   │   └── wsgi.py
│   ├── .env.example           # Plantilla de variables de entorno para Django
│   ├── manage.py              # CLI de administración de Django
│   └── requirements.txt       # Dependencias de Python para Django
│
├── .gitignore                 # Exclusiones de Git (entornos virtuales, .env, cache)
└── README.md                  # Documentación general del proyecto
```

---

## ⚙️ Requisitos Previos

Antes de ejecutar el proyecto, asegúrate de tener instalado:
* **Python 3.10 o superior** ([Descargar Python](https://www.python.org/downloads/))
* **MongoDB**:
  * **Opción Local**: [MongoDB Community Server](https://www.mongodb.com/try/download/community) o [MongoDB Compass](https://www.mongodb.com/products/tools/compass) ejecutándose en `mongodb://localhost:27017`.
  * **Opción en la Nube**: Cuenta y clúster activo en [MongoDB Atlas](https://www.mongodb.com/atlas).

---

## 🚀 1. Backend: Configuración y Ejecución (`techgear_api`)

La API REST gestiona las operaciones CRUD de **Productos** y el registro/consulta de **Pedidos**.

### Paso 1.1: Abrir la terminal y navegar a la carpeta
```powershell
cd techgear_api
```

### Paso 1.2: Crear y activar el entorno virtual
* **En Windows (PowerShell):**
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  ```
* **En macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### Paso 1.3: Instalar las dependencias
```powershell
pip install -r requirements.txt
```

### Paso 1.4: Configurar variables de entorno
Crea un archivo `.env` en la raíz de la carpeta `techgear_api/` basándote en `.env.example`:

* **Para MongoDB Local:**
  ```env
  MONGODB_URL=mongodb://localhost:27017
  MONGODB_DB_NAME=ambiente502
  ```

* **Para MongoDB Atlas:**
  ```env
  MONGODB_URL=mongodb+srv://<USUARIO>:<PASSWORD>@<CLUSTER>.mongodb.net/?retryWrites=true&w=majority
  MONGODB_DB_NAME=ambiente502
  ```
  *(Reemplaza `<USUARIO>`, `<PASSWORD>` y `<CLUSTER>` por tus credenciales de Atlas).*

### Paso 1.5: Iniciar el servidor de FastAPI
```powershell
uvicorn main:app --reload --port 8000
```

### 📍 Acceso y Documentación Interactiva
* **API Raíz:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
* **Documentación Interactiva (Swagger UI):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)
* **Documentación Alternativa (ReDoc):** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🌐 2. Frontend: Configuración y Ejecución (`techgear_web`)

La aplicación web en Django consume los servicios de `techgear_api` mediante peticiones HTTP asíncronas / REST y renderiza la interfaz gráfica.

> **Nota:** Abre una **segunda ventana de terminal** para ejecutar el servidor frontend mientras el backend permanece encendido.

### Paso 2.1: Navegar a la carpeta
```powershell
cd techgear_web
```

### Paso 2.2: Crear y activar el entorno virtual
* **En Windows (PowerShell):**
  ```powershell
  python -m venv venv
  .\venv\Scripts\Activate.ps1
  ```
* **En macOS / Linux:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```

### Paso 2.3: Instalar las dependencias
```powershell
pip install -r requirements.txt
```

### Paso 2.4: Configurar variables de entorno (Opcional)
Puedes crear un archivo `.env` en `techgear_web/` para apuntar a la URL de la API:
```env
FASTAPI_BASE_URL=http://127.0.0.1:8000
```
*(Si no se crea el archivo `.env`, tomará `http://127.0.0.1:8000` por defecto).*

### Paso 2.5: Aplicar migraciones iniciales de Django
```powershell
python manage.py migrate
```

### Paso 2.6: Iniciar el servidor de Django
Ejecútalo en el puerto `8080` (o `8001`) para evitar conflictos con el puerto `8000` de FastAPI:
```powershell
python manage.py runserver 8080
```

### 📍 Acceso a la Interfaz Web
* **Catálogo TechGear:** [http://127.0.0.1:8080/](http://127.0.0.1:8080/)

---

## 📋 Variables de Entorno

| Módulo | Variable | Descripción | Valor por Defecto / Ejemplo |
| :--- | :--- | :--- | :--- |
| `techgear_api` | `MONGODB_URL` | URI de conexión al servidor o clúster de MongoDB | `mongodb://localhost:27017` |
| `techgear_api` | `MONGODB_DB_NAME` | Nombre de la base de datos a utilizar | `ambiente502` |
| `techgear_web` | `FASTAPI_BASE_URL` | URL base donde responde la API de FastAPI | `http://127.0.0.1:8000` |

> ⚠️ **Importante sobre Seguridad:** Los archivos `.env` reales contienen información sensible y están excluidos del control de versiones mediante el archivo `.gitignore`. Nunca compartas tus contraseñas de MongoDB Atlas en repositorios públicos.

---

## 🔌 Resumen de Funcionalidades CRUD y Endpoints

### 📦 CRUD de Productos (Disponible en Web y API)
| Operación | Método HTTP | Endpoint API (`techgear_api`) | Ruta Web (`techgear_web`) | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| **Crear** | `POST` | `/productos/` | `/productos/nuevo/` | Registrar un nuevo producto |
| **Listar** | `GET` | `/productos/` | `/` | Visualizar el catálogo completo |
| **Obtener** | `GET` | `/productos/{id}` | `/checkout/{id}/` | Consultar detalle de un producto |
| **Editar** | `PUT` | `/productos/{id}` | `/productos/{id}/editar/` | Actualizar nombre, precio, stock o categoría |
| **Eliminar** | `DELETE` | `/productos/{id}` | `/productos/{id}/eliminar/` | Borrar un producto de MongoDB |

### 📑 CRUD de Pedidos (Disponible en Web y API)
| Operación | Método HTTP | Endpoint API (`techgear_api`) | Ruta Web (`techgear_web`) | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| **Crear** | `POST` | `/pedidos/` | `/checkout/{producto_id}/` | Registrar pedido y calcular total |
| **Listar** | `GET` | `/pedidos/` | `/pedidos/` | Historial de pedidos |
| **Obtener** | `GET` | `/pedidos/{id}` | `/pedidos/{id}/` | Detalle del pedido registrado |
| **Editar** | `PUT` | `/pedidos/{id}` | `/pedidos/{id}/editar/` | Cambiar cliente o estado (`pendiente`, `completado`, `cancelado`) |
| **Eliminar** | `DELETE` | `/pedidos/{id}` | `/pedidos/{id}/eliminar/` | Cancelar y eliminar un pedido |


---

## 🧪 Flujo de Prueba Rápida (Clase 5 - Flujo de Pedidos)

1. Inicia `techgear_api` en el puerto `8000` (`uvicorn main:app --reload --port 8000`).
2. Inicia `techgear_web` en el puerto `8080` (`python manage.py runserver 8080`).
3. Ingresa a `http://127.0.0.1:8000/docs` y crea un producto usando el endpoint `POST /productos/` (o si ya tienes productos en MongoDB).
4. Abre `http://127.0.0.1:8080/` en tu navegador.
5. Haz clic en el botón **"Pedir"** en uno de los productos de la grilla.
6. Serás redirigido a la vista de **Checkout** (`/checkout/<id>/`).
7. Ingresa el nombre del cliente (ej: `Juan Pérez`) y la cantidad de unidades deseadas.
8. Haz clic en **"Confirmar y Enviar Pedido"**.
9. Django procesará la solicitud enviando un `POST` a `http://127.0.0.1:8000/pedidos/` en FastAPI.
10. Verás la pantalla de **Confirmación de Pedido** con el ID generado en MongoDB y el cálculo automático del total.
11. Puedes consultar el historial completo de compras en la opción **"Pedidos"** del menú (`http://127.0.0.1:8080/pedidos/`).

---

## ☁️ Configuración de Despliegue en la Nube

### 🚀 Backend en Render (`techgear_api`)
* **Root Directory:** `techgear_api`
* **Build Command:** `pip install -r requirements.txt`
* **Start Command:** `uvicorn main:app --host 0.0.0.0 --port $PORT`
* **Variables de Entorno:**
  * `MONGODB_URL`: URI de conexión a MongoDB Atlas.
  * `MONGODB_DB_NAME`: `ambiente502`
* **URL:** [https://two-entregable-fastapi.onrender.com](https://two-entregable-fastapi.onrender.com)

### 🌐 Frontend en Vercel (`techgear_web`)
* **Root Directory:** `techgear_web`
* **Framework Preset:** `Other`
* **Variables de Entorno:**
  * `FASTAPI_BASE_URL`: `https://two-entregable-fastapi.onrender.com`
  * `DEBUG`: `False`
* **URL:** [https://2-entregable-fastapi-jqs4dyzzv-equipo-dinamita2.vercel.app](https://2-entregable-fastapi-jqs4dyzzv-equipo-dinamita2.vercel.app)

