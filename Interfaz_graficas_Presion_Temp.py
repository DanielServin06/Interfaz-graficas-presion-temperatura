import tkinter as tk
from tkinter import *
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import random
import time

class SensorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Interfaz para gráficas de temperatura y presión")
        
        # Datos iniciales
        self.tiempo = []
        self.temperatura = []
        self.presion = []
        self.simulacion_activa = False
        
        # Configurar la interfaz
        self.setup_interfaz()
    
    def setup_interfaz(self):
        """Esta función configura los elementos visuales de la aplicación"""
        # Frame principal 
        main_frame = tk.Frame(self.root, bg="#0E355F", padx=10, pady=10)
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Controles con botones clásicos
        control_frame = tk.Frame(main_frame, bg="#0E355F")
        control_frame.pack(pady=10)
        
        tk.Button(control_frame, text="Iniciar", command=self.iniciar_simulacion, 
                 bg="#e1e1e1", relief=tk.RAISED).pack(side=tk.LEFT, padx=5)
        tk.Button(control_frame, text="Detener", command=self.detener_simulacion,
                 bg="#e1e1e1", relief=tk.RAISED).pack(side=tk.LEFT, padx=5)
        
        # Etiquetas para valores actuales (versión clásica)
        values_frame = tk.Frame(main_frame, bg="white")
        values_frame.pack(pady=10)
        
        self.lbl_temp = tk.Label(values_frame, text="Temperatura: -- °C", 
                               font=('Arial', 12), bg="white")
        self.lbl_temp.pack(side=tk.LEFT, padx=20)
        
        self.lbl_pres = tk.Label(values_frame, text="Presión: -- hPa", 
                               font=('Arial', 12), bg="white")
        self.lbl_pres.pack(side=tk.LEFT, padx=20)
        
        # Configurar gráficas (esta parte sigue igual)
        self.setup_graficas(main_frame)
    
    def setup_graficas(self, parent):
        """Configura las gráficas de temperatura y presión"""
        # Crear figura para las gráficas
        self.fig, (self.ax_temp, self.ax_pres) = plt.subplots(2, 1, figsize=(8, 6))
        self.fig.tight_layout(pad=3.0)
        
        # Configurar gráfica de temperatura
        self.ax_temp.set_title('Temperatura')
        self.ax_temp.set_ylabel('°C')
        self.ax_temp.grid(True)
        
        # Configurar gráfica de presión
        self.ax_pres.set_title('Presión')
        self.ax_pres.set_ylabel('hPa')
        self.ax_pres.grid(True)
        
        # Añadir gráficas a la interfaz
        self.canvas = FigureCanvasTkAgg(self.fig, master=parent)
        self.canvas.draw()
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    def generar_datos(self):
        """Genera datos simulados de sensores"""
        # Obtener el último valor de tiempo o empezar en 0
        ultimo_tiempo = self.tiempo[-1] if self.tiempo else 0
        
        # Generar nuevos datos con patrones realistas
        nuevo_tiempo = ultimo_tiempo + 1
        nueva_temp = 20 + 10 * np.sin(nuevo_tiempo/10) + random.uniform(-1, 1)
        nueva_pres = 1000 + 50 * np.cos(nuevo_tiempo/5) + random.uniform(-10, 10)
        
        # Guardar los nuevos datos
        self.tiempo.append(nuevo_tiempo)
        self.temperatura.append(nueva_temp)
        self.presion.append(nueva_pres)
        
        # Mantener solo los últimos 50 puntos
        if len(self.tiempo) > 50:
            self.tiempo.pop(0)
            self.temperatura.pop(0)
            self.presion.pop(0)
    
    def actualizar_graficas(self):
        """Actualiza las gráficas con los datos más recientes"""
        if self.simulacion_activa:
            self.generar_datos()
            
            # Actualizar gráfica de temperatura
            self.ax_temp.clear()
            self.ax_temp.plot(self.tiempo, self.temperatura, 'r-')
            self.ax_temp.set_title('Temperatura')
            self.ax_temp.set_ylabel('°C')
            self.ax_temp.grid(True)
            
            # Actualizar gráfica de presión
            self.ax_pres.clear()
            self.ax_pres.plot(self.tiempo, self.presion, 'b-')
            self.ax_pres.set_title('Presión')
            self.ax_pres.set_ylabel('hPa')
            self.ax_pres.grid(True)
            
            # Redibujar las gráficas
            self.canvas.draw()
            
            # Actualizar etiquetas
            self.lbl_temp.config(text=f"Temperatura: {self.temperatura[-1]:.2f} °C")
            self.lbl_pres.config(text=f"Presión: {self.presion[-1]:.2f} hPa")
            
            # Programar próxima actualización
            self.root.after(500, self.actualizar_graficas)
    
    def iniciar_simulacion(self):
        """Inicia la simulación de datos"""
        if not self.simulacion_activa:
            self.simulacion_activa = True
            self.actualizar_graficas()
    
    def detener_simulacion(self):
        """Detiene la simulación de datos"""
        self.simulacion_activa = False

if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("800x600")
    root.config(bg="black")
    app = SensorApp(root)
    root.mainloop()