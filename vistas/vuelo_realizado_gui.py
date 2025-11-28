import tkinter as tk
from tkinter import ttk, messagebox
from controladores.vuelo_realizado_controlador import CtrlVueloRealizado
from controladores.programa_vuelo_controlador import CtrlProgramaVuelo
from modelo.aeronave import AeronaveEntidad

class VueloRealizadoGUI:
    def __init__(self, master=None):
        self.ctrl = CtrlVueloRealizado()
        self.ctrl_prog = CtrlProgramaVuelo()
        self.aer = AeronaveEntidad()
        self.master = master

        self.win = tk.Toplevel(master) if master else tk.Tk()
        self.win.title("Registrar Vuelo Realizado")
        self.win.geometry("420x280")

        self._build()

    def _build(self):
        frm = ttk.Frame(self.win, padding=10)
        frm.pack(fill="both", expand=True)

        ttk.Label(frm, text="Programa (vuelo):").grid(row=0, column=0, sticky="e")
        ttk.Label(frm, text="Serial aeronave:").grid(row=1, column=0, sticky="e")
        ttk.Label(frm, text="Fecha (YYYY-MM-DD):").grid(row=2, column=0, sticky="e")

        self.cb_prog = ttk.Combobox(frm, values=self._get_programas(), state="readonly", width=25)
        self.cb_aer = ttk.Combobox(frm, values=self._get_aeronaves(), state="readonly", width=25)
        self.e_fecha = ttk.Entry(frm, width=25)

        self.cb_prog.grid(row=0, column=1, pady=4)
        self.cb_aer.grid(row=1, column=1, pady=4)
        self.e_fecha.grid(row=2, column=1, pady=4)

        ttk.Button(frm, text="Registrar", command=self.registrar).grid(row=3, column=0, columnspan=2, pady=10)

        cols = ("id", "num", "fecha", "plazas", "modelo", "serial")
        self.tree = ttk.Treeview(frm, columns=cols, show="headings", height=6)
        for c, h in zip(cols, ["ID", "Vuelo", "Fecha", "Plazas", "Modelo", "Serial"]):
            self.tree.heading(c, text=h)
        self.tree.grid(row=4, column=0, columnspan=2)

        self._load_historial()

    def _get_programas(self):
        return [p[0] for p in self.ctrl_prog.listar()]

    def _get_aeronaves(self):
        return [a[0] for a in self.aer.listar()]  # seriales

    def registrar(self):
        num = self.cb_prog.get().strip()
        serial = self.cb_aer.get().strip()
        fecha = self.e_fecha.get().strip()

        if not num or not serial or not fecha:
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
            return

        msg = self.ctrl.registrar(num, int(serial), fecha)
        messagebox.showinfo("Resultado", msg)
        self._load_historial()

    def _load_historial(self):
        for r in self.tree.get_children():
            self.tree.delete(r)

        for f in self.ctrl.listar():
            self.tree.insert("", "end", values=f)
