from pydantic import BaseModel, Field
from typing import Optional

class ProductoBase(BaseModel):
    nombre: str
    descripcion: Optional[str] = None
    precio: float = Field(gt=0, description="El precio debe ser mayor a 0")
    stock: int = Field(ge=0, description="El stock no puede ser negativo")
    categoria: str

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(BaseModel):
    nombre: Optional[str] = None
    descripcion: Optional[str] = None
    precio: Optional[float] = Field(default=None, gt=0)
    stock: Optional[int] = Field(default=None, ge=0)
    categoria: Optional[str] = None

class ProductoResponse(ProductoBase):
    id: str

    class Config:
        json_schema_extra = {
            "example": {
                "id": "60d5ecb8b5c9c22b8c8b4567",
                "nombre": "Mesa de Madera",
                "descripcion": "Mesa de comedor para 4 personas",
                "precio": 150.0,
                "stock": 10,
                "categoria": "Muebles"
            }
        }
