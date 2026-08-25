# Tienda Online - Arquitectura de Microservicios (FastAPI + Django)

Este proyecto consiste en un sistema de tienda online estructurado en dos partes independientes:

1. **Backend (`/backend`)**: API REST asíncrona desarrollada con **FastAPI** y base de datos NoSQL **MongoDB** (utilizando Motor para soporte asíncrono). Gestiona el CRUD de productos y el registro/consulta de pedidos.
2. **Frontend (`/frontend`)**: Aplicación web desarrollada con **Django** que consume los servicios REST del backend para mostrar un catálogo interactivo de productos.

---

## 🛠️ Requisitos Previos

- **Python**: Versión 3.10 o superior.
- **MongoDB**: Una instancia local de MongoDB (ej. `mongodb://localhost:27017`) o un cluster en **MongoDB Atlas** (`mongodb+srv://...`).
- **Git** (opcional, para clonar el repositorio).

---

## 🔑 Variables de Entorno

Por seguridad, no se incluyen las credenciales ni contraseñas reales en el repositorio. Para configurar los entornos, puedes crear archivos `.env` en cada subdirectorio o exportar las variables directamente en la terminal.

### Backend (`/backend/.env`)

Crea un archivo `.env` dentro de la carpeta `backend/` con el siguiente contenido:

```env
# URL de conexión a MongoDB (Local o MongoDB Atlas)
# Ejemplo local:
MONGODB_URL=mongodb://localhost:27017

# Ejemplo MongoDB Atlas (Reemplaza <usuario>, <password> y <cluster> por tus credenciales sin publicar contraseñas reales):
# MONGODB_URL=mongodb+srv://<usuario>:<password>@<cluster>.mongodb.net/?retryWrites=true&w=majority
```

### Frontend (`/frontend/.env`)

Opcionalmente, puedes configurar la URL base del backend si se ejecuta en un host o puerto distinto:

```env
FASTAPI_BASE_URL=http://127.0.0.1:8000
```

---

## 🚀 Instalación y Ejecución Local

Sigue estos pasos para levantar ambos servidores localmente.

### 1. Servidor Backend (FastAPI + MongoDB)

Abre una terminal y dirígete al directorio `backend`:

```bash
cd backend
```

#### Crear y activar entorno virtual (Recomendado)

- **Linux / macOS:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```
- **Windows (PowerShell / CMD):**
  ```cmd
  python -m venv venv
  venv\Scripts\activate
  ```

#### Instalar dependencias

```bash
pip install -r requirements.txt
```

#### Configurar variable de entorno

Asegúrate de crear el archivo `.env` en la carpeta `backend/` como se describió anteriormente o exportar la variable:

```bash
export MONGODB_URL="mongodb://localhost:27017" # Linux/macOS
set MONGODB_URL="mongodb://localhost:27017"     # Windows CMD
```

#### Iniciar el servidor FastAPI

```bash
uvicorn main:app --reload
```

- El backend quedará ejecutándose en: `http://127.0.0.1:8000`
- Documentación interactiva Swagger UI: `http://127.0.0.1:8000/docs`
- Documentación interactiva ReDoc: `http://127.0.0.1:8000/redoc`

---

### 2. Servidor Frontend (Django)

Abre una **nueva terminal** (manteniendo el backend en ejecución) y dirígete al directorio `frontend`:

```bash
cd frontend
```

#### Crear y activar entorno virtual (Recomendado)

- **Linux / macOS:**
  ```bash
  python3 -m venv venv
  source venv/bin/activate
  ```
- **Windows (PowerShell / CMD):**
  ```cmd
  python -m venv venv
  venv\Scripts\activate
  ```

#### Instalar dependencias

```bash
pip install -r requirements.txt
```

#### Realizar migraciones (Base de datos SQLite de Django)

```bash
python manage.py migrate
```

#### Iniciar el servidor Django

```bash
python manage.py runserver
```

- El frontend quedará ejecutándose en: `http://127.0.0.1:8000/` (o `http://127.0.0.1:8000/catalogo/`)
- *Nota:* Si el puerto `8000` ya está ocupado por FastAPI, puedes especificar otro puerto para Django:
  ```bash
  python manage.py runserver 8001
  ```
  y acceder al frontend en `http://127.0.0.1:8001/catalogo/`.

---

## 📌 Resumen de Endpoints Principales del Backend

| Método | Ruta | Descripción |
| --- | --- | --- |
| `GET` | `/` | Mensaje de bienvenida |
| `GET` | `/productos/` | Listar todos los productos |
| `POST` | `/productos/` | Crear un producto |
| `GET` | `/productos/{id}` | Obtener detalle de un producto por ID |
| `PUT` | `/productos/{id}` | Actualizar un producto |
| `DELETE` | `/productos/{id}` | Eliminar un producto |
| `GET` | `/pedidos/` | Listar todos los pedidos |
| `POST` | `/pedidos/` | Crear un pedido |
| `GET` | `/pedidos/{id}` | Obtener detalle de un pedido por ID |
| `PUT` | `/pedidos/{id}` | Actualizar un pedido |
| `DELETE` | `/pedidos/{id}` | Eliminar un pedido |

---

## 📂 Estructura del Proyecto

```text
├── backend/
│   ├── schemas/        # Modelos y validaciones Pydantic (Producto, Pedido)
│   ├── database.py     # Conexión asíncrona a MongoDB con Motor
│   ├── main.py         # Endpoints FastAPI y lógica de la API REST
│   └── requirements.txt
├── frontend/
│   ├── catalogo/       # Aplicación Django (vistas, URLs, plantillas)
│   ├── config/         # Configuración del proyecto Django (settings.py)
│   ├── manage.py       # Script ejecutor de Django
│   └── requirements.txt
└── README.md
```
