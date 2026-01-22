from flask import Flask, render_template_string
from model import SensorModel
from controller import UPSController

app = Flask(__name__)

# Instanciar el Modelo y el Controlador
modelo = SensorModel()
controlador = UPSController(modelo)

# Diseño del Dashboard (Paso 4: Networking)
DASHBOARD_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Monitor UPS - Web Dashboard</title>
    <meta http-equiv="refresh" content="2">
    <style>
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; text-align: center; background-color: #1a1a1a; color: white; padding-top: 50px; }
        .container { border: 3px solid {{ color }}; display: inline-block; padding: 40px; border-radius: 20px; background-color: #262626; box-shadow: 0px 0px 20px {{ color }}; }
        h1 { margin-bottom: 10px; }
        .data { font-size: 48px; font-weight: bold; color: {{ color }}; }
        .status { font-size: 24px; margin-top: 10px; text-transform: uppercase; letter-spacing: 2px; }
        .footer { margin-top: 20px; font-size: 12px; color: #888; }
    </style>
</head>
<body>
    <div class="container">
        <h1>SISTEMA MONITOR UPS</h1>
        <hr style="border: 1px solid #444;">
        <div class="data">
            Temp: {{ temp }} <br>
            Hum: {{ hum }}
        </div>
        <div class="status">ESTADO: {{ estado }}</div>
        <div class="footer">Puerto de escucha: 8080 | Protocolo: TCP</div>
    </div>
</body>
</html>
"""

@app.route('/')
def index():
    # 1. Obtener datos del sensor desde el modelo
    t, h = modelo.leer_datos()
    
    # 2. Ejecutar la lógica de reglas y notificaciones del controlador
    # Esto activará el LED y el mensaje de Telegram si es necesario
    controlador.verificar_reglas(t, h)
    
    # 3. Lógica visual para el Dashboard
    if t is None:
        return render_template_string(DASHBOARD_HTML, 
                                     temp="--", 
                                     hum="--", 
                                     color="gray", 
                                     estado="ERROR: SENSOR QUITADO")
    
    # Definir colores según umbral (Paso 2: Regla de Alerta)
    if t > 28:
        color_dashboard = "#ff4444" # Rojo
        texto_estado = "CRÍTICO - ALERTA ENVIADA"
    else:
        color_dashboard = "#44ff44" # Verde
        texto_estado = "SISTEMA OK - NORMAL"

    return render_template_string(DASHBOARD_HTML, 
                                 temp=f"{t}°C", 
                                 hum=f"{h}%", 
                                 color=color_dashboard, 
                                 estado=texto_estado)

if __name__ == "__main__":
    # Importante: Escucha en todas las IPs en el puerto 8080 (Networking)
    app.run(host='0.0.0.0', port=8080, debug=False)
