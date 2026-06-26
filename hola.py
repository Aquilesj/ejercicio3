from http.server import SimpleHTTPRequestHandler, HTTPServer
from datetime import datetime
import numpy as np  # <-- Importación de la librería NumPy real

# 1. Creamos un arreglo unidimensional real con NumPy
datos_alumnos = np.array([5.5, 6.2, 4.0, 7.0, 5.8, 6.5])

# 2. Operaciones matemáticas reales usando funciones nativas de NumPy
# Convertimos a tipos estándar de Python (float, list) para poder formatearlos fácilmente en el HTML
promedio_curso = round(float(np.mean(datos_alumnos)), 2)
suma_total = float(np.sum(datos_alumnos))
valores_al_cuadrado = np.square(datos_alumnos[:3]).tolist()  # Elevamos al cuadrado las 3 primeras notas

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # Configuración de cabeceras HTTP de respuesta
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        
        # Captura de la hora actual del sistema del contenedor
        hora_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Estructura HTML que imita la interfaz visual de Jupyter Notebook
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Evaluación Docker + NumPy Real</title>
            <style>
                body {{ font-family: 'Courier New', Courier, monospace; background-color: #f7f7f7; margin: 40px; color: #333; }}
                .notebook {{ max-width: 800px; margin: 0 auto; background: white; border: 1px solid #cfcfcf; border-radius: 4px; box-shadow: 0 4px 12px rgba(0,0,0,0.05); }}
                .header {{ background-color: #f3f3f3; padding: 15px; border-bottom: 1px solid #cfcfcf; font-weight: bold; color: #ea5b11; display: flex; align-items: center; gap: 10px; }}
                .cell {{ padding: 15px; border-bottom: 1px solid #e0e0e0; }}
                .input {{ color: #000080; font-weight: bold; margin-bottom: 5px; }}
                .code {{ background: #f5f5f5; padding: 10px; border-radius: 3px; border-left: 4px solid #ea5b11; margin-bottom: 10px; white-space: pre-wrap; }}
                .output-label {{ color: #800000; font-weight: bold; margin-top: 10px; }}
                .output {{ background: #fff; padding: 10px; border: 1px dashed #ccc; border-radius: 3px; color: #333; }}
                .footer {{ font-size: 0.8em; text-align: center; color: #777; padding: 15px; background: #fafafa; }}
            </style>
        </head>
        <body>
            <div class="notebook">
                <div class="header">
                    <span>♃ jupyter</span> <span>| Evaluacion_Docker_Numpy.ipynb</span>
                </div>
                
                <!-- CELDA 1: Cálculo de Promedio -->
                <div class="cell">
                    <div class="input">In [1]:</div>
                    <div class="code">import numpy as np<br>data = np.array([5.5, 6.2, 4.0, 7.0, 5.8, 6.5])<br>print("Promedio del curso:", np.mean(data))</div>
                    <div class="output-label">Out [1]:</div>
                    <div class="output">Promedio del curso: <strong>{promedio_curso}</strong></div>
                </div>

                <!-- CELDA 2: Suma y Cuadrados -->
                <div class="cell">
                    <div class="input">In [2]:</div>
                    <div class="code">print("Suma de todas las notas:", np.sum(data))<br>print("Primeras notas al cuadrado:", np.square(data[:3]))</div>
                    <div class="output-label">Out [2]:</div>
                    <div class="output">
                        Suma de todas las notas: <strong>{suma_total}</strong><br>
                        Primeras notas al cuadrado: <strong>{valores_al_cuadrado}</strong>
                    </div>
                </div>

                <div class="footer">
                    Servidor activo en Docker | Hora de ejecución en contenedor: {hora_actual}
                </div>
            </div>
        </body>
        </html>
        """
        self.wfile.write(html.encode("utf-8"))

# Configuración del servidor para escuchar en el puerto 7000
puerto = 7000
server = HTTPServer(("0.0.0.0", puerto), MyHandler)
print(f"Servidor corriendo en el puerto {puerto}...")
server.serve_forever()
