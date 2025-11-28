import tkinter as tk
from vistas.aeropuerto_gui import AeropuertoGUI
from vistas.modelo_avion_gui import ModeloAvionGUI
from vistas.aeropuerto_modelo_gui import AeropuertoModeloGUI
from vistas.programa_vuelo_gui import ProgramaVueloGUI
from vistas.escala_tecnica_gui import EscalaTecnicaGUI
from vistas.vuelo_realizado_gui import VueloRealizadoGUI
from vistas.aeronave_gui import AeronaveGUI

class MainGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sistema de Gestión de Vuelos")
        self.root.geometry("400x800")
        self.root.resizable(False, False)

        tk.Label(self.root, text="Módulos del Sistema",
                 font=("Arial", 16, "bold")).pack(pady=20)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Button(frame, text="CU - 01 – Aeropuertos",
          width=25, command=self.open_aeropuertos).pack(pady=10)

        tk.Button(frame, text="CU - 02 – Modelos de Avión",
          width=25, command=self.open_modelos).pack(pady=10)
        
        tk.Button(frame, text="CU - 03 – Aeropuertos por Modelo",
          width=25, command=lambda: AeropuertoModeloGUI().run()).pack(pady=10)
        
        tk.Button(frame, text="CU - 04 – Programas de Vuelo",
          width=25, command=lambda: ProgramaVueloGUI().run()).pack(pady=10)
        
        tk.Button(frame, text="CU - 05 – Escalas Técnicas",
          width=25, command=lambda: EscalaTecnicaGUI().run()).pack(pady=10)
        
        tk.Button(frame, text="CU - 06 – Vuelo Realizado",
          width=25, command=lambda: VueloRealizadoGUI().run()).pack(pady=10)
        
        tk.Button(frame, text="Agregar Aeronaves",
          width=25, command=lambda: AeronaveGUI().run()).pack(pady=10)

    def open_aeropuertos(self):
        AeropuertoGUI().run()

    def open_modelos(self):
        ModeloAvionGUI().run()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    MainGUI().run()
