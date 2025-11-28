import tkinter as tk
from tkinter import ttk, messagebox
from controladores.modelo_avion_controlador import CtrlModeloAvion

class ModeloAvionGUI:
    def __init__(self, root):
        self.ctrl = CtrlModeloAvion()

        self.root = tk.Toplevel(root)
        self.root.title("Gestión de Modelos de Avión - CU02")
        self.root.geometry("650x420")
        self.root.resizable(False, False)

        self.create_widgets()
        self.load_data()

    def create_widgets(self):
        frame_form = tk.Frame(self.root, padx=10, pady=10)
        frame_form.pack(fill="x")

        tk.Label(frame_form, text="ID Modelo:").grid(row=0, column=0, sticky="w")
        tk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky="w")
        tk.Label(frame_form, text="Capacidad:").grid(row=2, column=0, sticky="w")

        self.id_modelo = tk.Entry(frame_form)
        self.nombre = tk.Entry(frame_form)
        self.capacidad = tk.Entry(frame_form)

        self.id_modelo.grid(row=0, column=1, padx=5, pady=2)
        self.nombre.grid(row=1, column=1, padx=5, pady=2)
        self.capacidad.grid(row=2, column=1, padx=5, pady=2)

        self.id_modelo.configure(state="readonly")

        # Botones
        frame_buttons = tk.Frame(self.root, pady=10)
        frame_buttons.pack(fill="x")

        tk.Button(frame_buttons, text="Agregar", width=12, command=self.agregar).grid(row=0, column=0, padx=10)
        tk.Button(frame_buttons, text="Modificar", width=12, command=self.modificar).grid(row=0, column=1, padx=10)
        tk.Button(frame_buttons, text="Eliminar", width=12, command=self.eliminar).grid(row=0, column=2, padx=10)
        tk.Button(frame_buttons, text="Limpiar", width=12, command=self.limpiar).grid(row=0, column=3, padx=10)

        # Tabla
        frame_table = tk.Frame(self.root)
        frame_table.pack(fill="both", expand=True)

        columns = ("id_modelo", "nombre_modelo", "capacidad")
        self.table = ttk.Treeview(frame_table, columns=columns, show="headings", height=12)

        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, width=180)

        self.table.pack(fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.cargar_desde_tabla)

    def load_data(self):
        for row in self.table.get_children():
            self.table.delete(row)

        modelos = self.ctrl.listar()
        for m in modelos:
            self.table.insert("", tk.END, values=m)

    def agregar(self):
        nombre = self.nombre.get().strip()
        capacidad = self.capacidad.get().strip()

        if not nombre or not capacidad:
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
            return

        try:
            capacidad = int(capacidad)
        except:
            messagebox.showerror("Error", "Capacidad debe ser un número.")
            return

        msg = self.ctrl.agregar(nombre, capacidad)
        messagebox.showinfo("Resultado", msg)
        self.load_data()

    def modificar(self):
        id_modelo = self.id_modelo.get().strip()

        if not id_modelo:
            messagebox.showwarning("Advertencia", "Seleccione un modelo.")
            return

        nombre = self.nombre.get().strip()
        capacidad = self.capacidad.get().strip()

        try:
            capacidad = int(capacidad)
        except:
            messagebox.showerror("Error", "Capacidad debe ser un número.")
            return

        msg = self.ctrl.modificar(id_modelo, nombre, capacidad)
        messagebox.showinfo("Resultado", msg)
        self.load_data()

    def eliminar(self):
        id_modelo = self.id_modelo.get().strip()

        if not id_modelo:
            messagebox.showwarning("Advertencia", "Seleccione un modelo.")
            return

        confirm = messagebox.askyesno("Confirmación", f"¿Eliminar modelo {id_modelo}?")
        if not confirm:
            return

        msg = self.ctrl.eliminar(id_modelo)
        messagebox.showinfo("Resultado", msg)
        self.load_data()
        self.limpiar()

    def cargar_desde_tabla(self, event):
        selected = self.table.selection()
        if not selected:
            return

        values = self.table.item(selected[0], "values")

        self.id_modelo.configure(state="normal")
        self.id_modelo.delete(0, tk.END)
        self.id_modelo.insert(0, values[0])
        self.id_modelo.configure(state="readonly")

        self.nombre.delete(0, tk.END)
        self.nombre.insert(0, values[1])

        self.capacidad.delete(0, tk.END)
        self.capacidad.insert(0, values[2])

    def limpiar(self):
        self.id_modelo.configure(state="normal")
        self.id_modelo.delete(0, tk.END)
        self.id_modelo.configure(state="readonly")
        self.nombre.delete(0, tk.END)
        self.capacidad.delete(0, tk.END)

    def run(self):
        self.root.mainloop()
