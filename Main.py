import tkinter as tk
from vistas.aeropuerto_gui import AeropuertoGUI
from vistas.modelo_avion_gui import ModeloAvionGUI
from vistas.aeropuerto_modelo_gui import AeropuertoModeloGUI
from vistas.programa_vuelo_gui import ProgramaVueloGUI

class MainGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sistema de Gestión de Vuelos")
        self.root.geometry("400x300")
        self.root.resizable(False, False)

        tk.Label(self.root, text="Módulos del Sistema",
                 font=("Arial", 16, "bold")).pack(pady=20)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        tk.Button(frame, text="CU01 – Aeropuertos",
                  width=25, command=self.open_aeropuertos).pack(pady=10)

        tk.Button(frame, text="CU02 – Modelos de Avión",
                  width=25, command=self.open_modelos).pack(pady=10)
        
        tk.Button(frame, text="CU03 – Aeropuertos por Modelo",
          width=25, command=lambda: AeropuertoModeloGUI().run()).pack(pady=10)
        
        tk.Button(frame, text="CU04 – Programas de Vuelo",
          width=25, command=lambda: ProgramaVueloGUI().run()).pack(pady=10)

    def open_aeropuertos(self):
        AeropuertoGUI().run()

    def open_modelos(self):
        ModeloAvionGUI().run()

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    MainGUI().run()
