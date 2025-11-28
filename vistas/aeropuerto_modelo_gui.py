import tkinter as tk
from tkinter import ttk, messagebox
from controladores.aeropuerto_modelo_controlador import AeropuertoModeloEntidad


class AeropuertoModeloGUI:
    def __init__(self, parent):

        # ---- CREAR VENTANA INDEPENDIENTE ----
        self.win = tk.Toplevel(parent)
        self.win.title("Gestión Aeropuerto ↔ Modelo")
        self.win.geometry("750x500")
        self.win.resizable(False, False)

        # Controlador
        self.controlador = AeropuertoModeloEntidad()

        # Frame principal
        self.frame = tk.Frame(self.win)
        self.frame.pack(padx=10, pady=10, fill="both", expand=True)

        self.create_widgets()

    # ============================================================
    def create_widgets(self):

        # ---------------- CAMPOS ----------------
        tk.Label(self.frame, text="Código Aeropuerto:").grid(row=0, column=0, sticky="w")
        self.codigo_entry = tk.Entry(self.frame, width=20)
        self.codigo_entry.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(self.frame, text="ID Modelo:").grid(row=1, column=0, sticky="w")
        self.modelo_entry = tk.Entry(self.frame, width=20)
        self.modelo_entry.grid(row=1, column=1, padx=5, pady=5)

        # ---------------- BOTONES ----------------
        btn_frame = tk.Frame(self.frame)
        btn_frame.grid(row=2, column=0, columnspan=2, pady=10)

        tk.Button(btn_frame, text="Insertar", width=13, command=self.insertar).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Eliminar", width=13, command=self.eliminar).grid(row=0, column=1, padx=5)
        tk.Button(btn_frame, text="Obtener", width=13, command=self.obtener).grid(row=0, column=2, padx=5)
        tk.Button(btn_frame, text="Listar Todo", width=13, command=self.listar_todo).grid(row=0, column=3, padx=5)
        tk.Button(btn_frame, text="Listar por Modelo", width=15, command=self.listar_por_modelo).grid(row=0, column=4, padx=5)

        # ---------------- TABLA ----------------
        columnas = ("aeropuerto", "modelo")
        self.tree = ttk.Treeview(self.frame, columns=columnas, show="headings", height=10)
        self.tree.grid(row=3, column=0, columnspan=2, sticky="nsew")

        self.tree.heading("aeropuerto", text="Código Aeropuerto")
        self.tree.heading("modelo", text="ID Modelo")

        self.tree.column("aeropuerto", width=150, anchor="center")
        self.tree.column("modelo", width=100, anchor="center")

        # Scrollbar
        scrollbar = ttk.Scrollbar(self.frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=3, column=2, sticky="ns")

        # Configurar expansión
        self.frame.rowconfigure(3, weight=1)
        self.frame.columnconfigure(1, weight=1)

    # ============================================================
    # CRUD
    # ============================================================
    def insertar(self):
        a = self.codigo_entry.get().strip()
        m = self.modelo_entry.get().strip()

        if not a or not m:
            messagebox.showwarning("Advertencia", "Debe llenar ambos campos.")
            return

        try:
            msg = self.controlador.insertar(a, m)
            messagebox.showinfo("Éxito", msg)
            self.listar_todo()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def eliminar(self):
        a = self.codigo_entry.get().strip()
        m = self.modelo_entry.get().strip()

        if not a or not m:
            messagebox.showwarning("Advertencia", "Ingrese ambos valores.")
            return

        try:
            msg = self.controlador.eliminar(a, m)
            messagebox.showinfo("Éxito", msg)
            self.listar_todo()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def obtener(self):
        a = self.codigo_entry.get().strip()
        m = self.modelo_entry.get().strip()

        if not a or not m:
            messagebox.showwarning("Advertencia", "Ingrese ambos valores.")
            return

        fila = self.controlador.obtener(a, m)

        for item in self.tree.get_children():
            self.tree.delete(item)

        if fila:
            self.tree.insert("", tk.END, values=fila)
        else:
            messagebox.showinfo("Sin resultados", "No existe esa relación.")

    def listar_todo(self):
        for item in self.tree.get_children():
            self.tree.delete(item)

        datos = self.controlador.listar_todo()

        for fila in datos:
            self.tree.insert("", tk.END, values=fila)

    def listar_por_modelo(self):
        m = self.modelo_entry.get().strip()

        if not m:
            messagebox.showwarning("Advertencia", "Ingrese un ID de modelo.")
            return

        for item in self.tree.get_children():
            self.tree.delete(item)

        datos = self.controlador.listar_por_modelo(m)

        if not datos:
            messagebox.showinfo("Sin resultados", "No hay aeropuertos asociados a este modelo.")
            return

        for f in datos:
            self.tree.insert("", tk.END, values=(f[0], m))
