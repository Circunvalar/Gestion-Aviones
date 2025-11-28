import tkinter as tk
from tkinter import ttk, messagebox
from controladores.modelo_avion_controlador import CtrlModeloAvion

class GestionarModelosAvionGUI(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.ctrl = CtrlModeloAvion()

        self.pack(fill="both", expand=True)
        self.crear_widgets()
        self.cargar_modelos()

    # ---------------------------------------------------------
    # WIDGETS
    # ---------------------------------------------------------
    def crear_widgets(self):
        # Título
        tk.Label(self, text="Gestión de Modelos de Avión",
                 font=("Arial", 16, "bold")).pack(pady=10)

        frm = tk.Frame(self)
        frm.pack(pady=10)

        # Entradas
        tk.Label(frm, text="ID Modelo").grid(row=0, column=0, sticky="e")
        tk.Label(frm, text="Nombre Modelo").grid(row=1, column=0, sticky="e")
        tk.Label(frm, text="Capacidad").grid(row=2, column=0, sticky="e")

        self.in_id = tk.Entry(frm)
        self.in_nombre = tk.Entry(frm)
        self.in_capacidad = tk.Entry(frm)

        self.in_id.grid(row=0, column=1)
        self.in_nombre.grid(row=1, column=1)
        self.in_capacidad.grid(row=2, column=1)

        # Botones
        btns = tk.Frame(self)
        btns.pack(pady=10)

        tk.Button(btns, text="Agregar", width=12,
                  command=self.agregar).grid(row=0, column=0, padx=5)
        tk.Button(btns, text="Modificar", width=12,
                  command=self.modificar).grid(row=0, column=1, padx=5)
        tk.Button(btns, text="Eliminar", width=12,
                  command=self.eliminar).grid(row=0, column=2, padx=5)
        tk.Button(btns, text="Consultar", width=12,
                  command=self.consultar).grid(row=0, column=3, padx=5)

        # Tabla
        self.tabla = ttk.Treeview(
            self, columns=("id", "nombre", "capacidad"), show="headings", height=10
        )
        self.tabla.heading("id", text="ID Modelo")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("capacidad", text="Capacidad")

        self.tabla.column("id", width=120)
        self.tabla.column("nombre", width=200)
        self.tabla.column("capacidad", width=100)

        self.tabla.pack(padx=10, pady=10)
        self.tabla.bind("<<TreeviewSelect>>", self.seleccion_tabla)

    # ---------------------------------------------------------
    # CARGAR LISTA
    # ---------------------------------------------------------
    def cargar_modelos(self):
        for row in self.tabla.get_children():
            self.tabla.delete(row)

        modelos = self.ctrl.listar()
        for m in modelos:
            self.tabla.insert("", "end", values=m)

    # ---------------------------------------------------------
    # EVENTO: AL SELECCIONAR EN TABLA
    # ---------------------------------------------------------
    def seleccion_tabla(self, event):
        sel = self.tabla.selection()
        if not sel:
            return

        valores = self.tabla.item(sel[0])["values"]
        self.in_id.delete(0, tk.END)
        self.in_nombre.delete(0, tk.END)
        self.in_capacidad.delete(0, tk.END)

        self.in_id.insert(0, valores[0])
        self.in_nombre.insert(0, valores[1])
        self.in_capacidad.insert(0, valores[2])

    # ---------------------------------------------------------
    # CRUD
    # ---------------------------------------------------------
    def agregar(self):
        id_m = self.in_id.get().strip()
        nombre = self.in_nombre.get().strip()
        capacidad = self.in_capacidad.get().strip()

        if not id_m or not nombre or not capacidad:
            messagebox.showwarning("Aviso", "Todos los campos son obligatorios.")
            return

        if not capacidad.isdigit() or int(capacidad) <= 0:
            messagebox.showerror("Error", "La capacidad debe ser un número > 0.")
            return

        msg = self.ctrl.agregar(id_m, nombre, int(capacidad))
        messagebox.showinfo("Resultado", msg)
        self.cargar_modelos()

    def modificar(self):
        id_m = self.in_id.get().strip()
        nombre = self.in_nombre.get().strip()
        capacidad = self.in_capacidad.get().strip()

        if not id_m:
            messagebox.showwarning("Aviso", "Seleccione un modelo.")
            return

        if not capacidad.isdigit() or int(capacidad) <= 0:
            messagebox.showerror("Error", "La capacidad debe ser un número > 0.")
            return

        msg = self.ctrl.modificar(id_m, nombre, int(capacidad))
        messagebox.showinfo("Resultado", msg)
        self.cargar_modelos()

    def eliminar(self):
        id_m = self.in_id.get().strip()

        if not id_m:
            messagebox.showwarning("Aviso", "Seleccione un modelo para eliminar.")
            return

        msg = self.ctrl.eliminar(id_m)
        if "Error" in msg:
            messagebox.showerror("Error", msg)
        else:
            messagebox.showinfo("Resultado", msg)

        self.cargar_modelos()

    def consultar(self):
        id_m = self.in_id.get().strip()
        if not id_m:
            self.cargar_modelos()
            return

        m = self.ctrl.obtener(id_m)
        if not m:
            messagebox.showerror("Error", "Modelo no encontrado.")
            return

        for row in self.tabla.get_children():
            self.tabla.delete(row)

        self.tabla.insert("", "end", values=m)
