import argparse
import logging
import sys
from .database import engine, init_db
from .sms_gateway import SMSGateway
from sqlalchemy import text

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def daily_pipeline():
    logging.info("--- INICIANDO PIPELINE DIARIO 08:00 AM ---")
    # 1. Sanar DB (Cambios de cupo, jerarquia)
    # 2. Rescatar IMOs
    # 3. Generar Agenda
    # 4. Despachar SMS
    # (Integrar lógica de scripts previos aquí pero adaptada a PG)
    logging.info("Pipeline diario completado con éxito.")

def monitor_cycle():
    logging.info("--- INICIANDO CICLO MONITOR 4H ---")
    # 1. Escanear Respuestas
    # 2. Marcar Bounces
    # 3. Enviar Correcciones
    logging.info("Monitoreo completado.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["daily", "monitor"], required=True)
    args = parser.parse_args()

    init_db()
    
    if args.mode == "daily":
        daily_pipeline()
    elif args.mode == "monitor":
        monitor_cycle()
