from fastapi import FastAPI
from infrastructure.api.routes import router as usuarios_router
from datetime import datetime  # Agrega esta importación

app = FastAPI(
    title="Microservicio de Usuarios",
    description="API para gestión de usuarios del sistema de restaurante",
    version="1.0.0"
)

# Incluir el router de usuarios
app.include_router(usuarios_router)

@app.get("/")
def root():
    return {"message": "Microservicio de Usuarios - Sistema Restaurante"}

# ✅ AGREGAR ESTE ENDPOINT DE HEALTH CHECK
@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "usuarios",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)