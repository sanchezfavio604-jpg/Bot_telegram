import adafruit_dht
import board
import RPi.GPIO as GPIO
import time

class SensorModel:
    def __init__(self):
        # Sensor en GPIO 4
        self.sensor = adafruit_dht.DHT11(board.D4)
        # LED en GPIO 17
        self.led_pin = 17
        GPIO.setmode(GPIO.BCM)
        GPIO.setwarnings(False)
        GPIO.setup(self.led_pin, GPIO.OUT)
        
        self.umbral = 28.0
        self.error_sensor_enviado = False

    def leer_datos(self):
        try:
            t = self.sensor.temperature
            h = self.sensor.humidity
            return t, h
        except Exception:
            return None, None

    def accionar_led(self, estado):
        """Esta es la función que faltaba"""
        GPIO.output(self.led_pin, estado)
