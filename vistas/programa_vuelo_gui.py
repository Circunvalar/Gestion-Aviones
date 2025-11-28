import tkinter as tk
from tkinter import ttk, messagebox
from controladores.programa_vuelo_controlador import CtrlProgramaVuelo
from controladores.aeropuerto_controlador import CtrlAeropuerto

class ProgramaVueloGUI:
    def __init__(self):
        self.ctrl = CtrlProgramaVuelo()
        self.ctrl_a = CtrlAeropuerto()

        self.root = tk.Toplevel()
        self.root.title("Programas de Vuelo - CU04")
        self.root.geometry("900x520")
        self.root.resizable(False, False)

        self.create_widgets()
        self.load_aeropuertos()
        self.load_data()

    def create_widgets(self):
        frame = tk.Frame(self.root, padx=10, pady=10)
        frame.pack(fill="x")

        labels = ["Número de vuelo", "Línea aérea", "Días (ej: Lun,Jue)", "Aeropuerto Origen", "Aeropuerto Destino"]
        for i, t in enumerate(labels):
            tk.Label(frame, text=t + ":").grid(row=i, column=0, sticky="w")

        self.num_vuelo = tk.Entry(frame)
        self.linea = tk.Entry(frame)
        self.dias = tk.Entry(frame)
        self.origen = ttk.Combobox(frame, width=40, state="readonly")
        self.destino = ttk.Combobox(frame, width=40, state="readonly")

        widgets = [self.num_vuelo, self.linea, self.dias, self.origen, self.destino]
        for i, w in enumerate(widgets):
            w.grid(row=i, column=1, padx=5, pady=3)

        frame_btn = tk.Frame(self.root)
        frame_btn.pack(pady=10)

        tk.Button(frame_btn, text="Agregar", width=12, command=self.agregar).grid(row=0, column=0, padx=8)
        tk.Button(frame_btn, text="Modificar", width=12, command=self.modificar).grid(row=0, column=1, padx=8)
        tk.Button(frame_btn, text="Eliminar", width=12, command=self.eliminar).grid(row=0, column=2, padx=8)
        tk.Button(frame_btn, text="Limpiar", width=12, command=self.limpiar).grid(row=0, column=3, padx=8)

        frame_table = tk.Frame(self.root)
        frame_table.pack(fill="both", expand=True)

        cols = ("num_vuelo","linea_aerea","dias_semana","origen","destino")
        self.table = ttk.Treeview(frame_table, columns=cols, show="headings", height=16)

        headings = {
            "num_vuelo":"Vuelo",
            "linea_aerea":"Línea Aérea",
            "dias_semana":"Días",
            "origen":"Origen (código - ciudad)",
            "destino":"Destino (código - ciudad)"
        }

        for c in cols:
            self.table.heading(c, text=headings[c])
            self.table.column(c, width=160)

        self.table.pack(fill="both", expand=True)
        self.table.bind("<<TreeviewSelect>>", self.cargar_desde_tabla)

    def load_aeropuertos(self):
        # obtener aeropuertos como "codigo - ciudad"
        aer = self.ctrl_a.listar()   # devuelve filas (codigo,nombre,ciudad,pais)
        valores = [f"{a[0]} - {a[2]}" for a in aer]
        self.origen["values"] = valores
        self.destino["values"] = valores

    def parse_codigo(self, valor_combo):
        # valor_combo es "CODIGO - CIUDAD", devolvemos CODIGO (ante " - ")
        if not valor_combo:
            return ""
        return valor_combo.split(" - ")[0].strip()

    def load_data(self):
        for r in self.table.get_children():
            self.table.delete(r)
        for p in self.ctrl.listar():
            # convertimos origen/destino a "codigo - ciudad" para mostrar
            origen_code = p[3]
            destino_code = p[4]

            # buscar ciudad por codigo
            ciudad_origen = self._ciudad_por_codigo(origen_code)
            ciudad_destino = self._ciudad_por_codigo(destino_code)

            origen_display = f"{origen_code} - {ciudad_origen}" if ciudad_origen else origen_code
            destino_display = f"{destino_code} - {ciudad_destino}" if ciudad_destino else destino_code

            self.table.insert("", tk.END, values=(p[0], p[1], p[2], origen_display, destino_display))

    def _ciudad_por_codigo(self, codigo):
        a = self.ctrl_a.obtener(codigo)
        if a:
            # a es (codigo, nombre, ciudad, pais)
            return a[2]
        return None

    def agregar(self):
        num = self.num_vuelo.get().strip()
        linea = self.linea.get().strip()
        dias = self.dias.get().strip()
        origen_val = self.origen.get().strip()
        destino_val = self.destino.get().strip()

        origen_code = self.parse_codigo(origen_val)
        destino_code = self.parse_codigo(destino_val)

        if not all([num, linea, dias, origen_code, destino_code]):
            messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
            return

        msg = self.ctrl.agregar(num, linea, dias, origen_code, destino_code)
        messagebox.showinfo("Resultado", msg)
        self.load_data()

    def modificar(self):
        num = self.num_vuelo.get().strip()
        linea = self.linea.get().strip()
        dias = self.dias.get().strip()
        origen_code = self.parse_codigo(self.origen.get().strip())
        destino_code = self.parse_codigo(self.destino.get().strip())

        if not num:
            messagebox.showwarning("Advertencia", "Seleccione un programa (número).")
            return

        msg = self.ctrl.modificar(num, linea, dias, origen_code, destino_code)
        messagebox.showinfo("Resultado", msg)
        self.load_data()

    def eliminar(self):
        num = self.num_vuelo.get().strip()
        if not num:
            messagebox.showwarning("Advertencia", "Seleccione un programa (número).")
            return

        confirm = messagebox.askyesno("Confirmación", f"¿Eliminar programa {num}?")
        if not confirm:
            return

        msg = self.ctrl.eliminar(num)
        messagebox.showinfo("Resultado", msg)
        self.load_data()
        self.limpiar()

    def cargar_desde_tabla(self, event):
        sel = self.table.selection()
        if not sel:
            return
        v = self.table.item(sel[0], "values")

        self.num_vuelo.delete(0, tk.END)
        self.num_vuelo.insert(0, v[0])

        self.linea.delete(0, tk.END)
        self.linea.insert(0, v[1])

        self.dias.delete(0, tk.END)
        self.dias.insert(0, v[2])

        # v[3] y v[4] están en formato "COD - CIUDAD"; seteamos los combos con ese texto
        self.origen.set(v[3])
        self.destino.set(v[4])

    def limpiar(self):
        self.num_vuelo.delete(0, tk.END)
        self.linea.delete(0, tk.END)
        self.dias.delete(0, tk.END)
        self.origen.set("")
        self.destino.set("")

    def run(self):
        self.root.mainloop()
