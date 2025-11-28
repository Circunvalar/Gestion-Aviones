import tkinter as tk
from tkinter import ttk, messagebox
from controladores.aeropuerto_modelo_controlador import CtrlAeropuertoModelo
from controladores.modelo_avion_controlador import CtrlModeloAvion

class AeropuertoModeloGUI:
    def __init__(self):
        self.ctrl = CtrlAeropuertoModelo()
        self.ctrl_modelo = CtrlModeloAvion()

        self.root = tk.Tk()
        self.root.title("Aeropuertos Operables por Modelo - CU03")
        self.root.geometry("750x500")
        self.root.resizable(False, False)

        self.create_widgets()
        self.load_modelos()

    def create_widgets(self):
        # ---------------------------- MODELO ----------------------------
        frame_modelo = tk.Frame(self.root, padx=10, pady=10)
        frame_modelo.pack(fill="x")

        tk.Label(frame_modelo, text="Modelo:").grid(row=0, column=0, sticky="w")

        self.combo_modelos = ttk.Combobox(frame_modelo, state="readonly", width=40)
        self.combo_modelos.grid(row=0, column=1, padx=5)
        self.combo_modelos.bind("<<ComboboxSelected>>", self.load_data)

        # ---------------------------- FORM ----------------------------
        frame_form = tk.Frame(self.root, padx=10, pady=10)
        frame_form.pack(fill="x")

        tk.Label(frame_form, text="Código Aeropuerto:").grid(row=0, column=0, sticky="w")
        self.codigo_aer = tk.Entry(frame_form)
        self.codigo_aer.grid(row=0, column=1, padx=5)

        # ---------------------------- BUTTONS ----------------------------
        frame_buttons = tk.Frame(self.root, pady=10)
        frame_buttons.pack(fill="x")

        tk.Button(frame_buttons, text="Agregar", width=12, command=self.agregar).grid(row=0, column=0, padx=10)
        tk.Button(frame_buttons, text="Eliminar", width=12, command=self.eliminar).grid(row=0, column=1, padx=10)
        tk.Button(frame_buttons, text="Limpiar", width=12, command=self.limpiar).grid(row=0, column=2, padx=10)

        # ---------------------------- TABLE ----------------------------
        frame_table = tk.Frame(self.root)
        frame_table.pack(fill="both", expand=True)

        columns = ("codigo", "nombre", "ciudad", "pais")
        self.table = ttk.Treeview(frame_table, columns=columns, show="headings", height=12)

        for col in columns:
            self.table.heading(col, text=col.capitalize())
            self.table.column(col, width=150)

        self.table.pack(fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.cargar_desde_tabla)

    def load_modelos(self):
        modelos = self.ctrl_modelo.listar()
        data = [f"{m[0]} - {m[1]}" for m in modelos]
        self.combo_modelos["values"] = data

    def get_selected_model_id(self):
        sel = self.combo_modelos.get()
        if not sel:
            return None
        return sel.split(" - ")[0]  # ID del modelo

    def load_data(self, event=None):
        for row in self.table.get_children():
            self.table.delete(row)

        id_modelo = self.get_selected_model_id()
        if not id_modelo:
            return

        aeropuertos = self.ctrl.listar(id_modelo)
        for a in aeropuertos:
            self.table.insert("", tk.END, values=a)

    def agregar(self):
        id_modelo = self.get_selected_model_id()
        codigo = self.codigo_aer.get().strip()

        if not id_modelo or not codigo:
            messagebox.showwarning("Advertencia", "Seleccione un modelo y escriba el aeropuerto.")
            return

        msg = self.ctrl.agregar(codigo, id_modelo)
        messagebox.showinfo("Resultado", msg)
        self.load_data()

    def eliminar(self):
        id_modelo = self.get_selected_model_id()
        codigo = self.codigo_aer.get().strip()

        if not codigo:
            messagebox.showwarning("Advertencia", "Seleccione un aeropuerto de la tabla.")
            return

        msg = self.ctrl.eliminar(codigo, id_modelo)
        messagebox.showinfo("Resultado", msg)
        self.load_data()
        self.limpiar()

    def cargar_desde_tabla(self, event):
        selected = self.table.selection()
        if not selected:
            return

        values = self.table.item(selected[0], "values")

        self.codigo_aer.delete(0, tk.END)
        self.codigo_aer.insert(0, values[0])

    def limpiar(self):
        self.codigo_aer.delete(0, tk.END)

    def run(self):
        self.root.mainloop()
