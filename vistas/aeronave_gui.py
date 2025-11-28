import tkinter as tk
from tkinter import ttk, messagebox

from controladores.aeronave_controlador import CtrlAeronave
from controladores.modelo_avion_controlador import CtrlModeloAvion

class AeronaveGUI:
    def __init__(self, master=None):
        self.ctrl = CtrlAeronave()
        self.ctrl_modelo = CtrlModeloAvion()

        self.master = master
        self.win = tk.Toplevel(master) if master else tk.Tk()
        self.win.title("Gestión de Aeronaves")
        self.win.geometry("460x350")

        self._build()

    def _build(self):
        frm = ttk.Frame(self.win, padding=10)
        frm.pack(fill="both", expand=True)

        # -----------------------------
        # CAMPOS
        # -----------------------------
        ttk.Label(frm, text="Modelo de avión:").grid(row=0, column=0, sticky="e")

        modelos = self._get_modelos()
        self.cb_modelos = ttk.Combobox(frm, state="readonly", values=modelos, width=30)
        self.cb_modelos.grid(row=0, column=1, pady=5)

        ttk.Button(frm, text="Registrar Aeronave", command=self.registrar).grid(
            row=1, column=0, columnspan=2, pady=10
        )

        # -----------------------------
        # TABLA
        # -----------------------------
        cols = ("serial", "modelo")
        self.tree = ttk.Treeview(frm, columns=cols, show="headings", height=10)

        self.tree.heading("serial", text="Serial")
        self.tree.heading("modelo", text="ID Modelo")

        self.tree.grid(row=2, column=0, columnspan=2)

        self.cargar_lista()

    # -------------------------------------
    # CARGAR LISTAS
    # -------------------------------------
    def _get_modelos(self):
        modelos = self.ctrl_modelo.listar()
        return [f"{m[0]} - {m[1]}" for m in modelos]

    def cargar_lista(self):
        for x in self.tree.get_children():
            self.tree.delete(x)

        for a in self.ctrl.listar():
            # a = (serial, id_modelo)
            self.tree.insert("", "end", values=a)

    # -------------------------------------
    # REGISTRAR AERONAVE
    # -------------------------------------
    def registrar(self):
        sel = self.cb_modelos.get()

        if not sel:
            messagebox.showwarning("Advertencia", "Seleccione un modelo.")
            return

        id_modelo = int(sel.split(" - ")[0])

        msg = self.ctrl.agregar(id_modelo)
        messagebox.showinfo("Resultado", msg)
        self.cargar_lista()
