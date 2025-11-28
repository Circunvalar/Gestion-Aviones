import tkinter as tk

from vistas.aeropuerto_gui import AeropuertoGUI
from vistas.modelo_avion_gui import ModeloAvionGUI
from vistas.aeropuerto_modelo_gui import AeropuertoModeloGUI
from vistas.programa_vuelo_gui import ProgramaVueloGUI
from vistas.escala_tecnica_gui import EscalaTecnicaGUI
from vistas.vuelo_realizado_gui import VueloRealizadoGUI
from vistas.aeronave_gui import AeronaveGUI
from vistas.escala_realizada_gui import EscalaRealizadaGUI
from vistas.cu08_gui import GestionarModelosAvionGUI
from vistas.cu09_gui import GestionarAeropuertosOperablesGUI
from vistas.consultas_gui import ConsultasGUI

class MainGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Sistema de Gestión de Vuelos")
        self.root.geometry("420x800")
        self.root.resizable(False, False)

        tk.Label(self.root, text="Módulos del Sistema",
                 font=("Arial", 16, "bold")).pack(pady=20)

        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        # --------------------------------------------------------------------
        # BOTONES
        # --------------------------------------------------------------------
        botones = [
            ("CU - 01 – Aeropuertos", AeropuertoGUI),
            ("CU - 02 – Modelos de Avión", ModeloAvionGUI),
            ("CU - 03 – Aeropuertos por Modelo", AeropuertoModeloGUI),
            ("CU - 04 – Programas de Vuelo", ProgramaVueloGUI),
            ("CU - 05 – Escalas Técnicas", EscalaTecnicaGUI),
            ("CU - 06 – Vuelo Realizado", VueloRealizadoGUI),
            ("Agregar Aeronaves", AeronaveGUI),
            ("CU - 07 – Escalas Realizadas", EscalaRealizadaGUI),
            ("CU - 08 – Gestion Modelos Avion", GestionarModelosAvionGUI),
            ("CU - 09 – Gestion Mantenimiento", GestionarAeropuertosOperablesGUI),
            ("Consultas", ConsultasGUI),
            ("Salir", self.root.quit)
        ]

        for texto, clase in botones:
            tk.Button(
                frame,
                text=texto,
                width=25,
                command=lambda c=clase: c(self.root)  # << NO más Toplevel aquí
            ).pack(pady=10)

    # ------------------------------------------------------------------------
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    MainGUI().run()
