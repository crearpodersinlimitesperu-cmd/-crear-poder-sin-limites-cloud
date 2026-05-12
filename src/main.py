import os
import threading
import time
import schedule
from fastapi import FastAPI
from .database import engine
from sqlalchemy import text
from .pipeline import daily_pipeline, monitor_cycle

app = FastAPI(title="CREAR CLOUD API (Free Tier)")

def run_scheduler():
    """Hilo secundario para ejecutar tareas cron de forma gratuita."""
    print("--- SCHEDULER INTERNO INICIADO ---")
    
    # Tarea Diaria 08:00 AM (Hora Lima aproximada)
    # Render suele usar UTC, 13:00 UTC = 08:00 AM Lima
    schedule.every().day.at("13:00").do(daily_pipeline)
    
    # Monitoreo cada 4 horas
    schedule.every(4).hours.do(monitor_cycle)
    
    while True:
        schedule.run_pending()
        time.sleep(60)

# Iniciar el scheduler en un hilo separado al arrancar la app
scheduler_thread = threading.Thread(target=run_scheduler, daemon=True)
scheduler_thread.start()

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
        "scheduler": "ACTIVE",
        "timestamp": time.ctime()
    }

@app.get("/")
def read_root():
    return {"message": "CREAR Global 2026 - All-in-One Cloud Node Activo (Free Tier)"}

@app.post("/trigger/daily")
def trigger_daily():
    """Endpoint manual para forzar el pipeline diario."""
    threading.Thread(target=daily_pipeline).start()
    return {"message": "Pipeline diario iniciado en segundo plano"}
