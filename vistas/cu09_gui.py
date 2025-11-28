import tkinter as tk
from tkinter import ttk, messagebox

from controladores.aeropuerto_modelo_controlador import CtrlAeropuertoModelo
from controladores.aeropuerto_controlador import CtrlAeropuerto
from controladores.modelo_avion_controlador import CtrlModeloAvion


class GestionarAeropuertosOperablesGUI:
    def __init__(self, root):
        self.root = tk.Toplevel(root)
        self.root.title("CU09 - Gestionar Aeropuertos Operables por Modelo")
        self.root.geometry("850x500")
        self.root.resizable(False, False)

        # Controladores
        self.ctrl_rel = CtrlAeropuertoModelo()
        self.ctrl_aerop = CtrlAeropuerto()
        self.ctrl_modelo = CtrlModeloAvion()

        # Componentes GUI
        self.crear_widgets()
        self.cargar_modelos()
        self.cargar_aeropuertos()
        self.cargar_relaciones()

    # ---------------------------------------------------------
    # GUI
    # ---------------------------------------------------------
    def crear_widgets(self):

        # ---------------- FRAME SUPERIOR ----------------
        frm_top = ttk.LabelFrame(self.root, text="Asociar Aeropuerto a Modelo", padding=10)
        frm_top.place(x=20, y=20, width=810, height=150)

        ttk.Label(frm_top, text="Modelo:").place(x=20, y=20)
        self.cmb_modelos = ttk.Combobox(frm_top, state="readonly", width=25)
        self.cmb_modelos.place(x=120, y=20)

        ttk.Label(frm_top, text="Aeropuerto:").place(x=400, y=20)
        self.cmb_aeropuertos = ttk.Combobox(frm_top, state="readonly", width=25)
        self.cmb_aeropuertos.place(x=520, y=20)

        btn_agregar = ttk.Button(frm_top, text="Agregar Relación", command=self.agregar_relacion)
        btn_agregar.place(x=300, y=70)

        # ---------------- FRAME LISTA POR MODELO ----------------
        frm_lista1 = ttk.LabelFrame(self.root, text="Aeropuertos operables por modelo", padding=10)
        frm_lista1.place(x=20, y=180, width=400, height=300)

        ttk.Label(frm_lista1, text="Seleccionar modelo:").place(x=10, y=5)
        self.cmb_filtro_modelo = ttk.Combobox(frm_lista1, state="readonly", width=25)
        self.cmb_filtro_modelo.place(x=10, y=30)
        self.cmb_filtro_modelo.bind("<<ComboboxSelected>>", self.filtrar_por_modelo)

        self.lst_modelo = tk.Listbox(frm_lista1)
        self.lst_modelo.place(x=10, y=70, width=360, height=190)

        ttk.Button(frm_lista1, text="Actualizar", command=self.cargar_relaciones).place(x=150, y=265)

        # ---------------- FRAME LISTA TOTAL ----------------
        frm_lista2 = ttk.LabelFrame(self.root, text="Todas las relaciones registradas", padding=10)
        frm_lista2.place(x=440, y=180, width=390, height=300)

        self.lst_total = tk.Listbox(frm_lista2)
        self.lst_total.place(x=10, y=20, width=360, height=210)

        ttk.Button(frm_lista2, text="Eliminar Seleccionada", command=self.eliminar_relacion).place(x=130, y=240)

    # ---------------------------------------------------------
    # CARGAS INICIALES
    # ---------------------------------------------------------
    def cargar_modelos(self):
        modelos = self.ctrl_modelo.listar()
        self.modelos = {f"{m[0]} - {m[1]}": m[0] for m in modelos}

        self.cmb_modelos["values"] = list(self.modelos.keys())
        self.cmb_filtro_modelo["values"] = ["Todos"] + list(self.modelos.keys())

        if modelos:
            self.cmb_modelos.current(0)
            self.cmb_filtro_modelo.current(0)

    def cargar_aeropuertos(self):
        aeropuertos = self.ctrl_aerop.listar()
        self.aeropuertos = {f"{a[0]} - {a[1]}": a[0] for a in aeropuertos}

        self.cmb_aeropuertos["values"] = list(self.aeropuertos.keys())

        if aeropuertos:
            self.cmb_aeropuertos.current(0)

    # ---------------------------------------------------------
    # CARGAR RELACIONES EN LISTAS
    # ---------------------------------------------------------
    def cargar_relaciones(self):
        self.lst_total.delete(0, tk.END)
        self.lst_modelo.delete(0, tk.END)

        relaciones = self.ctrl_rel.listar_todo()
        for r in relaciones:
            self.lst_total.insert(
                tk.END,
                f"Aero: {r[0]} | Modelo: {r[1]}"
            )

        self.filtrar_por_modelo()

    # ---------------------------------------------------------
    # FILTRO POR MODELO
    # ---------------------------------------------------------
    def filtrar_por_modelo(self, event=None):
        self.lst_modelo.delete(0, tk.END)

        sel = self.cmb_filtro_modelo.get()
        if sel == "Todos" or not sel:
            return

        id_modelo = self.modelos[sel]
        lista = self.ctrl_rel.listar_por_modelo(id_modelo)

        for a in lista:
            self.lst_modelo.insert(
                tk.END,
                f"{a[0]} - {a[1]} ({a[2]}, {a[3]})"
            )

    # ---------------------------------------------------------
    # AGREGAR
    # ---------------------------------------------------------
    def agregar_relacion(self):
        modelo_sel = self.cmb_modelos.get()
        aerop_sel = self.cmb_aeropuertos.get()

        if not modelo_sel or not aerop_sel:
            messagebox.showerror("Error", "Seleccione modelo y aeropuerto.")
            return

        id_modelo = self.modelos[modelo_sel]
        codigo = self.aeropuertos[aerop_sel]

        msg = self.ctrl_rel.agregar(codigo, id_modelo)

        if "Error" in msg:
            messagebox.showerror("Error", msg)
        else:
            messagebox.showinfo("OK", msg)
            self.cargar_relaciones()

    # ---------------------------------------------------------
    # ELIMINAR
    # ---------------------------------------------------------
    def eliminar_relacion(self):

        sel = self.lst_total.curselection()
        if not sel:
            messagebox.showerror("Error", "Seleccione una relación para eliminar.")
            return

        texto = self.lst_total.get(sel[0])  
        # Formato: "Aero: XXX | Modelo: YYY"
        partes = texto.replace("Aero:", "").replace("Modelo:", "")
        codigo, id_modelo = partes.split("|")
        codigo = codigo.strip()
        id_modelo = int(id_modelo.strip())

        msg = self.ctrl_rel.eliminar(codigo, id_modelo)

        if "Error" in msg:
            messagebox.showerror("Error", msg)
        else:
            messagebox.showinfo("OK", msg)
            self.cargar_relaciones()
