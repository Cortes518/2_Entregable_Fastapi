from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ItemPedido(BaseModel):
    producto_id: str
    cantidad: int = Field(gt=0)
    precio_unitario: float = Field(gt=0)

class PedidoCreate(BaseModel):
    cliente: str
    productos: List[ItemPedido]

class PedidoUpdate(BaseModel):
    cliente: Optional[str] = None
    estado: Optional[str] = None  # pendiente, completado, cancelado

class PedidoResponse(BaseModel):
    id: str
    cliente: str
    productos: List[ItemPedido]
    total: float
    estado: str
    fecha_creacion: datetime

    class Config:
        json_schema_extra = {
            "example": {
                "id": "60d5ecb8b5c9c22b8c8b9999",
                "cliente": "Juan Pérez",
                "productos": [
                    {
                        "producto_id": "60d5ecb8b5c9c22b8c8b4567",
                        "cantidad": 2,
                        "precio_unitario": 150.0
                    }
                ],
                "total": 300.0,
                "estado": "pendiente",
                "fecha_creacion": "2026-08-20T12:00:00"
            }
        }
