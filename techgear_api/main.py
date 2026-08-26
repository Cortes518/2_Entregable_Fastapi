from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from bson import ObjectId
from typing import List
from datetime import datetime

from database import productos_collection, pedidos_collection, test_connection
from schemas.producto import ProductoCreate, ProductoUpdate, ProductoResponse
from schemas.pedido import PedidoCreate, PedidoUpdate, PedidoResponse

app = FastAPI(
    title="TechGear API - Tienda Online (MongoDB + FastAPI)",
    description="API RESTful para la gestión de Productos (CRUD) y Registro de Pedidos de TechGear.",
    version="1.0.0"
)

# Habilitar CORS para permitir peticiones desde cualquier origen (Django, Render, etc.)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Helper para formatear documentos de MongoDB a formato JSON con "id" de tipo string
def serializar_documento(doc: dict) -> dict:
    if doc:
        doc["id"] = str(doc["_id"])
        del doc["_id"]
    return doc

@app.on_event("startup")
async def startup_db_client():
    await test_connection()

@app.get("/", tags=["Inicio"])
def inicio():
    return {
        "mensaje": "¡Bienvenido a la API REST de TechGear!",
        "documentacion": "Visita /docs para probar los endpoints interactivos con Swagger UI."
    }

# ==========================================
# ENDPOINTS DE PRODUCTOS (CRUD)
# ==========================================

@app.post("/productos/", response_model=ProductoResponse, status_code=status.HTTP_201_CREATED, tags=["Productos"])
async def crear_producto(producto: ProductoCreate):
    nuevo_producto = producto.model_dump()
    resultado = await productos_collection.insert_one(nuevo_producto)
    doc_creado = await productos_collection.find_one({"_id": resultado.inserted_id})
    return serializar_documento(doc_creado)

@app.get("/productos/", response_model=List[ProductoResponse], tags=["Productos"])
async def listar_productos():
    productos = []
    cursor = productos_collection.find()
    async for doc in cursor:
        productos.append(serializar_documento(doc))
    return productos

@app.get("/productos/{id}", response_model=ProductoResponse, tags=["Productos"])
async def obtener_producto(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID de producto no válido")
    
    doc = await productos_collection.find_one({"_id": ObjectId(id)})
    if not doc:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    return serializar_documento(doc)

@app.put("/productos/{id}", response_model=ProductoResponse, tags=["Productos"])
async def actualizar_producto(id: str, producto_update: ProductoUpdate):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID de producto no válido")
    
    datos_actualizados = {k: v for k, v in producto_update.model_dump().items() if v is not None}
    
    if not datos_actualizados:
        raise HTTPException(status_code=400, detail="No se enviaron datos para actualizar")
    
    resultado = await productos_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": datos_actualizados}
    )
    
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    doc = await productos_collection.find_one({"_id": ObjectId(id)})
    return serializar_documento(doc)

@app.delete("/productos/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Productos"])
async def eliminar_producto(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID de producto no válido")
    
    resultado = await productos_collection.delete_one({"_id": ObjectId(id)})
    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    
    return None

# ==========================================
# ENDPOINTS DE PEDIDOS (Registro y Consulta)
# ==========================================

@app.post("/pedidos/", response_model=PedidoResponse, status_code=status.HTTP_201_CREATED, tags=["Pedidos"])
async def crear_pedido(pedido: PedidoCreate):
    datos_pedido = pedido.model_dump()
    
    # Calcular automáticamente el total sumando (cantidad * precio_unitario) de cada producto
    total_calculado = sum(item["cantidad"] * item["precio_unitario"] for item in datos_pedido["productos"])
    
    documento_pedido = {
        "cliente": datos_pedido["cliente"],
        "productos": datos_pedido["productos"],
        "total": total_calculado,
        "estado": "pendiente",
        "fecha_creacion": datetime.now()
    }
    
    resultado = await pedidos_collection.insert_one(documento_pedido)
    doc_creado = await pedidos_collection.find_one({"_id": resultado.inserted_id})
    return serializar_documento(doc_creado)

@app.get("/pedidos/", response_model=List[PedidoResponse], tags=["Pedidos"])
async def listar_pedidos():
    pedidos = []
    cursor = pedidos_collection.find()
    async for doc in cursor:
        pedidos.append(serializar_documento(doc))
    return pedidos

@app.get("/pedidos/{id}", response_model=PedidoResponse, tags=["Pedidos"])
async def obtener_pedido(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID de pedido no válido")
    
    doc = await pedidos_collection.find_one({"_id": ObjectId(id)})
    if not doc:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    
    return serializar_documento(doc)

@app.put("/pedidos/{id}", response_model=PedidoResponse, tags=["Pedidos"])
async def actualizar_pedido(id: str, pedido_update: PedidoUpdate):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID de pedido no válido")
    
    datos_actualizados = {k: v for k, v in pedido_update.model_dump().items() if v is not None}
    
    if not datos_actualizados:
        raise HTTPException(status_code=400, detail="No se enviaron datos para actualizar")
    
    resultado = await pedidos_collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": datos_actualizados}
    )
    
    if resultado.matched_count == 0:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    
    doc = await pedidos_collection.find_one({"_id": ObjectId(id)})
    return serializar_documento(doc)

@app.delete("/pedidos/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Pedidos"])
async def eliminar_pedido(id: str):
    if not ObjectId.is_valid(id):
        raise HTTPException(status_code=400, detail="ID de pedido no válido")
    
    resultado = await pedidos_collection.delete_one({"_id": ObjectId(id)})
    if resultado.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Pedido no encontrado")
    
    return None
