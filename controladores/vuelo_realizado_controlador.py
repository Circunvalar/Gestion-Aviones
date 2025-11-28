from modelo.vuelo_realizado import VueloRealizadoEntidad
from modelo.programa_vuelo import ProgramaVueloEntidad
from modelo.aeronave import AeronaveEntidad
from modelo.modelo_avion import ModeloAvionEntidad
from datetime import datetime

class CtrlVueloRealizado:
    def __init__(self):
        self.ent = VueloRealizadoEntidad()
        self.prog = ProgramaVueloEntidad()
        self.aer = AeronaveEntidad()
        self.mod = ModeloAvionEntidad()

    def registrar(self, num_vuelo, serial, fecha):
        # validar programa
        p = self.prog.obtener(num_vuelo)
        if not p:
            return "Error: el programa de vuelo no existe."

        # validar aeronave
        aer = self.aer.obtener(serial)
        if not aer:
            return "Error: el serial de aeronave no existe."

        # aer = (serial, id_modelo)
        id_modelo = aer[1]

        # validar modelo
        modelo = self.mod.obtener(id_modelo)
        if not modelo:
            return "Error: modelo de aeronave inexistente."

        capacidad = modelo[2] if len(modelo) > 2 else 0

        ok = self.ent.insertar(num_vuelo, fecha, capacidad, id_modelo, serial)
        return "Vuelo registrado." if ok is True else f"Error: {ok}"

    def listar(self):
        return self.ent.listar()
    
    def obtener(self, id_vuelo_real):
        vuelo = self.ent.obtener(id_vuelo_real)
        if not vuelo:
            return None
        return vuelo

