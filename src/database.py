import os
import sqlite3
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL and DATABASE_URL.startswith("postgres://"):
    DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

engine = create_engine(DATABASE_URL)

def get_connection():
    return engine.connect()

def migrate_sqlite_to_pg(sqlite_path):
    """Carga datos de SQLite y los inyecta en PostgreSQL."""
    print(f"Migrando {sqlite_path} a PostgreSQL...")
    conn_sq = sqlite3.connect(sqlite_path)
    
    # Lista de tablas a migrar
    tables = ['participantes', 'logs', 'desertores']
    
    for table in tables:
        try:
            df = pd.read_sql(f"SELECT * FROM {table}", conn_sq)
            # Limpiar nombres de columnas si es necesario
            df.to_sql(table, engine, if_exists='replace', index=False)
            print(f"Tabla '{table}' migrada con {len(df)} registros.")
        except Exception as e:
            print(f"Error migrando tabla {table}: {e}")
    
    conn_sq.close()

def init_db():
    """Asegura que los esquemas basicos existen."""
    with engine.connect() as conn:
        conn.execute(text("""
            CREATE TABLE IF NOT EXISTS system_config (
                key TEXT PRIMARY KEY,
                value TEXT
            )
        """))
        conn.commit()
