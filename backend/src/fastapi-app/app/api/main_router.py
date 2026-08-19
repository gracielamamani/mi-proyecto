from fastapi import APIRouter
from app.api.routes import auth, tasks, categories # <- Importar aquí

api_router = APIRouter()

# ... (Rutas existentes) ...

# Registrar tu nueva capa web:
api_router.include_router(categories.router, prefix="/categories", tags=["Categorías"])