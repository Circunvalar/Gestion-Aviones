import tkinter as tk
from tkinter import ttk, messagebox
from controladores.aeropuerto_controlador import CtrlAeropuerto

class AeropuertoGUI:
    def __init__(self, root):
        self.root = tk.Toplevel(root)
        self.root.title("Gestión de Aeropuertos")
        self.root.geometry("800x500")
        self.root.resizable(False, False)

        # Controlador
        self.ctrl = CtrlAeropuerto()

        self.create_widgets()
        self.load_data()

    def create_widgets(self):
        frame_form = tk.Frame(self.root, padx=10, pady=10)
        frame_form.pack(fill="x")

        tk.Label(frame_form, text="Código:").grid(row=0, column=0, sticky="w")
        tk.Label(frame_form, text="Nombre:").grid(row=1, column=0, sticky="w")
        tk.Label(frame_form, text="Ciudad:").grid(row=2, column=0, sticky="w")
        tk.Label(frame_form, text="País:").grid(row=3, column=0, sticky="w")

        self.codigo = tk.Entry(frame_form)
        self.nombre = tk.Entry(frame_form)
        self.ciudad = tk.Entry(frame_form)
        self.pais = tk.Entry(frame_form)

        self.codigo.grid(row=0, column=1, padx=5, pady=2)
        self.nombre.grid(row=1, column=1, padx=5, pady=2)
        self.ciudad.grid(row=2, column=1, padx=5, pady=2)
        self.pais.grid(row=3, column=1, padx=5, pady=2)

        frame_buttons = tk.Frame(self.root, pady=10)
        frame_buttons.pack(fill="x")

        tk.Button(frame_buttons, text="Agregar", width=12, command=self.agregar).grid(row=0, column=0, padx=10)
        tk.Button(frame_buttons, text="Modificar", width=12, command=self.modificar).grid(row=0, column=1, padx=10)
        tk.Button(frame_buttons, text="Eliminar", width=12, command=self.eliminar).grid(row=0, column=2, padx=10)
        tk.Button(frame_buttons, text="Limpiar", width=12, command=self.limpiar).grid(row=0, column=3, padx=10)

        frame_table = tk.Frame(self.root)
        frame_table.pack(fill="both", expand=True)

        columns = ("codigo", "nombre", "ciudad", "pais")
        self.table = ttk.Treeview(frame_table, columns=columns, show="headings", height=12)

        for col in columns:
            self.table.heading(col, text=col.capitalize())
            self.table.column(col, width=150)

        self.table.pack(fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.cargar_desde_tabla)

    def load_data(self):
        for row in self.table.get_children():
            self.table.delete(row)

        aeropuertos = self.ctrl.listar()
        for a in aeropuertos:
            self.table.insert("", tk.END, values=a)

    def get_form_data(self):
        return (
            self.codigo.get().strip(),
            self.nombre.get().strip(),
            self.ciudad.get().strip(),
            self.pais.get().strip()
        )

    def agregar(self):
        codigo, nombre, ciudad, pais = self.get_form_data()

        if not all([codigo, nombre, ciudad, pais]):
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
            return

        msg = self.ctrl.agregar(codigo, nombre, ciudad, pais)
        messagebox.showinfo("Resultado", msg)
        self.load_data()

    def modificar(self):
        codigo, nombre, ciudad, pais = self.get_form_data()

        if not codigo:
            messagebox.showwarning("Advertencia", "Debe seleccionar un aeropuerto.")
            return

        msg = self.ctrl.modificar(codigo, nombre, ciudad, pais)
        messagebox.showinfo("Resultado", msg)
        self.load_data()

    def eliminar(self):
        codigo = self.codigo.get().strip()

        if not codigo:
            messagebox.showwarning("Advertencia", "Seleccione un aeropuerto para eliminar.")
            return

        confirm = messagebox.askyesno(
            "Confirmación",
            f"¿Seguro que desea eliminar el aeropuerto '{codigo}'?"
        )
        if not confirm:
            return

        msg = self.ctrl.eliminar(codigo)
        messagebox.showinfo("Resultado", msg)
        self.load_data()
        self.limpiar()

    def cargar_desde_tabla(self, event):
        selected = self.table.selection()
        if not selected:
            return

        values = self.table.item(selected[0], "values")

        self.codigo.delete(0, tk.END)
        self.codigo.insert(0, values[0])
        self.nombre.delete(0, tk.END)
        self.nombre.insert(0, values[1])
        self.ciudad.delete(0, tk.END)
        self.ciudad.insert(0, values[2])
        self.pais.delete(0, tk.END)
        self.pais.insert(0, values[3])

    def limpiar(self):
        self.codigo.delete(0, tk.END)
        self.nombre.delete(0, tk.END)
        self.ciudad.delete(0, tk.END)
        self.pais.delete(0, tk.END)

    def run(self):
        self.root.mainloop()
