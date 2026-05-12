import argparse
import sys
import os
from pathlib import Path

# Agregar src al path
sys.path.append(str(Path(__file__).resolve().parent.parent / "src"))

from database import migrate_sqlite_to_pg

def run():
    parser = argparse.ArgumentParser(description="Migrador SQLite -> PostgreSQL")
    parser.add_argument("--file", required=True, help="Ruta al archivo .db de SQLite")
    args = parser.parse_args()

    if not os.path.exists(args.file):
        print(f"Error: No se encuentra el archivo {args.file}")
        return

    migrate_sqlite_to_pg(args.file)
    print("Migración finalizada con éxito.")

if __name__ == "__main__":
    run()
