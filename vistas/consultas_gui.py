import tkinter as tk
from tkinter import ttk, messagebox
from controladores.consultas_controlador import CtrlConsultas
from controladores.aeropuerto_controlador import CtrlAeropuerto
from controladores.modelo_avion_controlador import CtrlModeloAvion
from controladores.programa_vuelo_controlador import CtrlProgramaVuelo


class ConsultasGUI:
    def __init__(self, parent=None):
        self.parent = parent
        self.ctrl = CtrlConsultas()
        self.ctrl_aero = CtrlAeropuerto()
        self.ctrl_modelo = CtrlModeloAvion()
        self.ctrl_pv = CtrlProgramaVuelo()

        self.root = tk.Toplevel(self.parent)
        self.root.title("Consultas del Sistema")
        self.root.geometry("900x600")
        self.root.resizable(False, False)

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True)

        self.tab1 = tk.Frame(self.notebook)
        self.tab2 = tk.Frame(self.notebook)
        self.tab3 = tk.Frame(self.notebook)

        self.notebook.add(self.tab1, text="Programas por Aeropuerto")
        self.notebook.add(self.tab2, text="Aeronaves por Modelo")
        self.notebook.add(self.tab3, text="Escalas por Vuelo")

        self.build_tab1()
        self.build_tab2()
        self.build_tab3()

    # ------------------------------------------------------------------
    # CONSULTA 1 - Programas por Aeropuerto
    # ------------------------------------------------------------------
    def build_tab1(self):
        tk.Label(self.tab1, text="Código Aeropuerto:").pack(pady=5)
        self.cb_aero = ttk.Combobox(self.tab1, width=40, state="readonly")

        aer = self.ctrl_aero.listar()
        self.cb_aero["values"] = [a[1] for a in aer]

        self.cb_aero.pack()

        tk.Button(self.tab1, text="Consultar",
                  command=self.consulta1).pack(pady=10)

        cols = ("num_vuelo", "linea", "dias")
        self.table1 = ttk.Treeview(self.tab1, columns=cols, show="headings", height=20)
        for c in cols:
            self.table1.heading(c, text=c.upper())
            self.table1.column(c, width=200)
        self.table1.pack(fill="both", expand=True)

    def consulta1(self):
        codigo = self.cb_aero.get().strip()
        for r in self.table1.get_children():
            self.table1.delete(r)

        if not codigo:
            messagebox.showwarning("Atención", "Seleccione un aeropuerto.")
            return

        rows = self.ctrl.programas_por_aeropuerto(codigo)
        for row in rows:
            self.table1.insert("", tk.END, values=row)

    # ------------------------------------------------------------------
    # CONSULTA 2 - Aeronaves por Modelo
    # ------------------------------------------------------------------
    def build_tab2(self):
        tk.Label(self.tab2, text="Modelo:").pack(pady=5)
        self.cb_modelo = ttk.Combobox(self.tab2, width=40, state="readonly")

        modelos = self.ctrl_modelo.listar()
        self.cb_modelo["values"] = [f"{m[0]} - {m[1]}" for m in modelos]

        self.cb_modelo.pack()

        tk.Button(self.tab2, text="Consultar",
                  command=self.consulta2).pack(pady=10)

        cols = ("matricula", "capacidad", "anio")
        self.table2 = ttk.Treeview(self.tab2, columns=cols, show="headings", height=20)
        for c in cols:
            self.table2.heading(c, text=c.upper())
            self.table2.column(c, width=200)
        self.table2.pack(fill="both", expand=True)

    def consulta2(self):
        modelo = self.cb_modelo.get().strip()
        for r in self.table2.get_children():
            self.table2.delete(r)

        if not modelo:
            messagebox.showwarning("Atención", "Seleccione un modelo.")
            return

        id_modelo = modelo.split(" - ")[0]

        rows = self.ctrl.aeronaves_por_modelo(id_modelo)
        for row in rows:
            self.table2.insert("", tk.END, values=row)

    # ------------------------------------------------------------------
    # CONSULTA 3 - Escalas por Vuelo
    # ------------------------------------------------------------------
    def build_tab3(self):
        tk.Label(self.tab3, text="Número de vuelo:").pack(pady=5)
        self.cb_vuelo = ttk.Combobox(self.tab3, width=40, state="readonly")

        vuelos = self.ctrl_pv.listar()
        self.cb_vuelo["values"] = [v[0] for v in vuelos]

        self.cb_vuelo.pack()

        tk.Button(self.tab3, text="Consultar",
                  command=self.consulta3).pack(pady=10)

        cols = ("aeropuerto", "ciudad", "fecha", "duracion")
        self.table3 = ttk.Treeview(self.tab3, columns=cols, show="headings", height=20)
        for c in cols:
            self.table3.heading(c, text=c.upper())
            self.table3.column(c, width=200)
        self.table3.pack(fill="both", expand=True)

    def consulta3(self):
        vuelo = self.cb_vuelo.get().strip()
        for r in self.table3.get_children():
            self.table3.delete(r)

        if not vuelo:
            messagebox.showwarning("Atención", "Seleccione un vuelo.")
            return

        rows = self.ctrl.escalas_por_vuelo(vuelo)
        for row in rows:
            self.table3.insert("", tk.END, values=row)
