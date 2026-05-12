from fastapi import FastAPI
from database import engine
from sqlalchemy import text
import os

app = FastAPI(title="CREAR CLOUD API")

@app.get("/health")
def health_check():
    db_status = "UP"
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
    except Exception as e:
        db_status = f"DOWN: {str(e)}"
        
    return {
        "status": "OPERATIONAL",
        "database": db_status,
        "environment": os.getenv("RENDER_SERVICE_NAME", "local"),
        "timestamp": os.popen("date /t").read().strip() if os.name == 'nt' else os.popen("date").read().strip()
    }

@app.get("/")
def read_root():
    return {"message": "Sistema CREAR Global 2026 - Cloud Node Activo"}
