import os
import requests
from dotenv import load_dotenv

load_dotenv()

class UPSController:
    def __init__(self, model):
        self.model = model
        # Forzamos los datos que ya probaste y funcionaron
        self.token = "7594837067:AAFvaoWX2IKxp1DT_TzhHWo4f5O-HbB-WDA"
        self.chat_id = "5202645025"
        self.url_api = f"https://api.telegram.org/bot{self.token}/sendMessage"
        self.alerta_enviada = False

    def enviar_telegram(self, mensaje):
        print(f"--- INTENTANDO ENVIAR A TELEGRAM: {mensaje} ---")
        payload = {"chat_id": self.chat_id, "text": mensaje}
        try:
            response = requests.post(self.url_api, data=payload, timeout=10)
            print(f"Respuesta API: {response.status_code} - {response.text}")
        except Exception as e:
            print(f"Error de red: {e}")

    def verificar_reglas(self, t, h):
        # TEST: Si la temperatura existe, intenta enviar algo siempre (solo para probar)
        # Una vez que funcione, borraremos esta línea
        # self.enviar_telegram(f"Test Lectura: {t}") 

        if t is None:
            if not self.model.error_sensor_enviado:
                self.enviar_telegram("❌ ERROR: Sensor desconectado.")
                self.model.error_sensor_enviado = True
            return

        self.model.error_sensor_enviado = False

        if t > 28:
            self.model.accionar_led(True)
            if not self.alerta_enviada:
                msg = f"⚠️ ALERTA UPS: Temperatura Crítica detectada. Valor: {t}°C. Humedad: {h}%."
                self.enviar_telegram(msg)
                self.alerta_enviada = True
        else:
            self.model.accionar_led(False)
            if self.alerta_enviada:
                msg = f"✅ ESTADO NORMAL: Temperatura normalizada. Valor: {t}°C. Humedad: {h}%."
                self.enviar_telegram(msg)
                self.alerta_enviada = False
