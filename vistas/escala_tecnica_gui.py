import tkinter as tk
from tkinter import ttk, messagebox
from controladores.escala_tecnica_controlador import CtrlEscalaTecnica
from controladores.aeropuerto_controlador import CtrlAeropuerto
from controladores.programa_vuelo_controlador import CtrlProgramaVuelo

class EscalaTecnicaGUI(tk.Toplevel):

    def __init__(self, master=None):
        super().__init__(master)
        self.title("Gestión de Escalas Técnicas")
        self.geometry("650x430")

        self.ctrl = CtrlEscalaTecnica()
        self.ctrl_prog = CtrlProgramaVuelo()
        self.ctrl_aero = CtrlAeropuerto()

        self._crear_widgets()

    # ------------------------------------------------------
    #   UI
    # ------------------------------------------------------
    def _crear_widgets(self):
        frame = ttk.Frame(self)
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        # Programa de vuelo
        ttk.Label(frame, text="Número de vuelo:").grid(row=0, column=0, sticky="w")
        self.cb_prog = ttk.Combobox(frame, state="readonly", width=15)
        self.cb_prog.grid(row=0, column=1, sticky="w")
        self._cargar_programas()

        ttk.Button(frame, text="Cargar escalas", command=self.load_data)\
            .grid(row=0, column=2, padx=10)

        # Tabla
        cols = ("orden", "aeropuerto")
        self.tabla = ttk.Treeview(frame, columns=cols, show="headings", height=10)
        self.tabla.heading("orden", text="ORDEN")
        self.tabla.heading("aeropuerto", text="AEROPUERTO")
        self.tabla.column("orden", width=80, anchor="center")
        self.tabla.column("aeropuerto", width=250)

        self.tabla.grid(row=1, column=0, columnspan=3, pady=10)

        # Aeropuerto
        ttk.Label(frame, text="Aeropuerto escala:").grid(row=2, column=0, sticky="w")
        self.cb_aero = ttk.Combobox(frame, state="readonly", width=40)
        self.cb_aero.grid(row=2, column=1, sticky="w")
        self._cargar_aeropuertos()

        # Botones CRUD
        ttk.Button(frame, text="Agregar", width=12, command=self.agregar)\
            .grid(row=3, column=0, pady=15)

        ttk.Button(frame, text="Modificar", width=12, command=self.modificar)\
            .grid(row=3, column=1)

        ttk.Button(frame, text="Eliminar", width=12, command=self.eliminar)\
            .grid(row=3, column=2)

    # ------------------------------------------------------
    #   CARGAR DATOS
    # ------------------------------------------------------
    def _cargar_programas(self):
        datos = self.ctrl_prog.listar()
        self.cb_prog["values"] = [d[0] for d in datos]

    def _cargar_aeropuertos(self):
        datos = self.ctrl_aero.listar()
        self.cb_aero["values"] = [f"{d[0]} - {d[2]}" for d in datos]

    # ------------------------------------------------------
    #   CRUD
    # ------------------------------------------------------
    def load_data(self):
        self.tabla.delete(*self.tabla.get_children())
        num_v = self.cb_prog.get()

        if not num_v:
            return

        escalas = self.ctrl.listar(num_v)
        for orden, aero in escalas:
            self.tabla.insert("", "end", values=(orden, aero))

    def agregar(self):
        num = self.cb_prog.get().strip()
        a_combo = self.cb_aero.get().strip()

        if not num:
            messagebox.showwarning("Advertencia", "Seleccione un programa de vuelo.")
            return

        if not a_combo:
            messagebox.showwarning("Advertencia", "Seleccione un aeropuerto.")
            return

        aeropuerto = a_combo.split(" - ")[0]

        # Siguiente orden automático
        escalas = self.ctrl.listar(num)
        next_order = (max([e[0] for e in escalas]) + 1) if escalas else 1

        msg = self.ctrl.agregar(num, next_order, aeropuerto)
        messagebox.showinfo("Resultado", msg)

        self.load_data()

    def modificar(self):
        num = self.cb_prog.get().strip()
        sel = self.tabla.selection()

        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione una escala.")
            return

        a_combo = self.cb_aero.get().strip()
        if not a_combo:
            messagebox.showwarning("Advertencia", "Seleccione un aeropuerto.")
            return

        aeropuerto = a_combo.split(" - ")[0]
        orden = int(self.tabla.item(sel)["values"][0])

        msg = self.ctrl.modificar(num, orden, aeropuerto)
        messagebox.showinfo("Resultado", msg)

        self.load_data()

    def eliminar(self):
        num = self.cb_prog.get().strip()
        sel = self.tabla.selection()

        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione una escala.")
            return

        orden = int(self.tabla.item(sel)["values"][0])

        msg = self.ctrl.eliminar(num, orden)
        messagebox.showinfo("Resultado", msg)

        self.load_data()
