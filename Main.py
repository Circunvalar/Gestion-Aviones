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

        # --------------------------------------------------------------------
        # CU01 – Aeropuertos
        # --------------------------------------------------------------------
        tk.Button(frame, text="CU - 01 – Aeropuertos",
                  width=25, command=self.open_aeropuertos).pack(pady=10)

        # --------------------------------------------------------------------
        # CU02 – Modelos de Avión
        # --------------------------------------------------------------------
        tk.Button(frame, text="CU - 02 – Modelos de Avión",
                  width=25, command=self.open_modelos).pack(pady=10)

        # --------------------------------------------------------------------
        # CU03 – Aeropuertos por Modelo
        # --------------------------------------------------------------------
        tk.Button(frame, text="CU - 03 – Aeropuertos por Modelo",
                  width=25, command=self.open_aeropuerto_modelo).pack(pady=10)

        # --------------------------------------------------------------------
        # CU04 – Programas de Vuelo
        # --------------------------------------------------------------------
        tk.Button(frame, text="CU - 04 – Programas de Vuelo",
                  width=25, command=self.open_programa_vuelo).pack(pady=10)

        # --------------------------------------------------------------------
        # CU05 – Escalas Técnicas
        # --------------------------------------------------------------------
        tk.Button(frame, text="CU - 05 – Escalas Técnicas",
                  width=25, command=self.open_escala_tecnica).pack(pady=10)

        # --------------------------------------------------------------------
        # CU06 – Vuelo Realizado
        # --------------------------------------------------------------------
        tk.Button(frame, text="CU - 06 – Vuelo Realizado",
                  width=25, command=self.open_vuelo_realizado).pack(pady=10)

        # --------------------------------------------------------------------
        # Aeronaves (nuevo módulo)
        # --------------------------------------------------------------------
        tk.Button(frame, text="Agregar Aeronaves",
                  width=25, command=self.open_aeronaves).pack(pady=10)

        # --------------------------------------------------------------------
        # CU07 – Escalas Realizadas
        # --------------------------------------------------------------------
        tk.Button(frame, text="CU - 07 – Escalas Realizadas",
                  width=25, command=self.abrir_escalas_realizadas).pack(pady=10)
        
         # --------------------------------------------------------------------
        # CU07 – Escalas Realizadas
        # --------------------------------------------------------------------
        tk.Button(frame, text="CU - 08 – Gestion Modelos Avion",
                  width=25, command=self.abrir_gestion_modelo).pack(pady=10)

    # ------------------------------------------------------------------------
    # Apertura de módulos en ventanas independientes
    # ------------------------------------------------------------------------
    def open_aeropuertos(self):
        ventana = tk.Toplevel(self.root)
        AeropuertoGUI(ventana)

    def open_modelos(self):
        ventana = tk.Toplevel(self.root)
        ModeloAvionGUI(ventana)

    def open_aeropuerto_modelo(self):
        ventana = tk.Toplevel(self.root)
        AeropuertoModeloGUI(ventana)

    def open_programa_vuelo(self):
        ventana = tk.Toplevel(self.root)
        ProgramaVueloGUI(ventana)

    def open_escala_tecnica(self):
        ventana = tk.Toplevel(self.root)
        EscalaTecnicaGUI(ventana)

    def open_vuelo_realizado(self):
        ventana = tk.Toplevel(self.root)
        VueloRealizadoGUI(ventana)

    def open_aeronaves(self):
        ventana = tk.Toplevel(self.root)
        AeronaveGUI(ventana)

    def abrir_escalas_realizadas(self):
        ventana = tk.Toplevel(self.root)
        EscalaRealizadaGUI(ventana)
    
    def abrir_gestion_modelo(self):
        ventana = tk.Toplevel(self.root)
        GestionarModelosAvionGUI(ventana)

    # ------------------------------------------------------------------------
    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    MainGUI().run()
