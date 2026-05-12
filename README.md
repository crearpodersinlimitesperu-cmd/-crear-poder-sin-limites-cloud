# ☁️ CREAR Global 2026: Cloud Architecture

Sistema autónomo y 'headless' para la orquestación de campañas, monitoreo de respuestas y gestión de participantes.

## 🚀 Despliegue Rápido (Render)

1. **GitHub**: Sube esta carpeta (`crear-poder-sin-limites-cloud`) a un repositorio nuevo.
2. **PostgreSQL**: Crea una base de datos PostgreSQL en Render (Free Tier).
3. **Web Service**:
   - Runtime: `Python 3`
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `uvicorn src.main:app --host 0.0.0.0 --port $PORT`
4. **Persistent Disk**: Agregue un disco de 1GB montado en `/data`.
5. **Environment Variables**:
   - `DATABASE_URL`: Copiar de la base de datos creada.
   - `TWILIO_SID` / `TWILIO_TOKEN`: De tu consola Twilio.
   - `EMAIL_PASS`: El App Password de Gmail (`bgsl xjus xsmn pzqd`).
6. **Cron Jobs**:
   - **Diario (8 AM)**: `0 13 * * *` -> `python src/pipeline.py --mode daily`
   - **Monitor (4h)**: `0 */4 * * *` -> `python src/pipeline.py --mode monitor`

## 🛠️ Migración Inicial
Para subir tus datos locales a la nube, ejecuta:
```bash
python scripts/migrate_sqlite_to_pg.py --file torre_control.db
```

## 📊 Monitoreo
Accede a `https://tu-url.render.com/health` para verificar el estado de la conexión a la base de datos y el sistema.
Los logs detallados están disponibles en el Dashboard de Render bajo la pestaña **Logs**.

---
*Disciplina genera resultados; la improvisación genera caos.*
