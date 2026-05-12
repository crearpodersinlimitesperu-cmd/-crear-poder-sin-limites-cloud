import os
import time
import logging
from twilio.rest import Client
from dotenv import load_dotenv

load_dotenv()

class SMSGateway:
    def __init__(self):
        self.device_id = os.getenv("MACRODROID_DEVICE_ID")
        self.event_name = os.getenv("MACRODROID_EVENT_NAME", "enviar_sms")
        
    def send_sms(self, to_phone, message, retries=3):
        """Envía un SMS disparando el Webhook de MacroDroid en el celular."""
        if not self.device_id:
            logging.warning(f"SIMULACION SMS a {to_phone}: {message}")
            return True

        # Normalizar teléfono (últimos 9 dígitos)
        tel_limpio = "".join(filter(str.isdigit, str(to_phone)))[-9:]
        
        url = f"https://trigger.macrodroid.com/{self.device_id}/{self.event_name}"
        params = {'numero': tel_limpio, 'mensaje': message}

        for attempt in range(retries):
            try:
                r = requests.get(url, params=params, timeout=15)
                if r.status_code == 200:
                    logging.info(f"MacroDroid disparado para {tel_limpio}")
                    # Delay para evitar saturación del celular (importante en cloud)
                    time.sleep(4) 
                    return True
                else:
                    logging.error(f"Error MacroDroid ({r.status_code}) para {tel_limpio}")
            except Exception as e:
                logging.error(f"Fallo de conexión a MacroDroid (Intento {attempt+1}): {e}")
                time.sleep(5)
        
        return False

    def send_whatsapp(self, to_phone, message):
        """Fallback a WhatsApp si es necesario (requiere configuración extra en Twilio)."""
        # ... lógica similar con prefix 'whatsapp:'
        pass
