import os
from motor.motor_asyncio import AsyncIOMotorClient
from dotenv import load_dotenv

load_dotenv()

# URL de conexión (funciona con MongoDB Atlas o Mongo Compass local)
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")

# Inicializar cliente de Motor
client = AsyncIOMotorClient(MONGODB_URL)

# Base de datos del proyecto
DB_NAME = os.getenv("MONGODB_DB_NAME", "ambiente502")
database = client[DB_NAME]

# Colecciones
productos_collection = database.productos
pedidos_collection = database.pedidos

# Función helper para verificar conexión
async def test_connection():
    try:
        await client.admin.command("ping")
        print("[OK] Conexion exitosa a MongoDB")
    except Exception as e:
        print(f"[ERROR] Error al conectar a MongoDB: {e}")

