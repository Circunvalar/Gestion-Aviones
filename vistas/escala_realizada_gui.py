import tkinter as tk
from tkinter import ttk, messagebox
from controladores.escala_realizada_controlador import CtrlEscalaRealizada
from controladores.vuelo_realizado_controlador import CtrlVueloRealizado
from controladores.escala_tecnica_controlador import CtrlEscalaTecnica


class EscalaRealizadaGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Registrar Escalas Realizadas")

        self.ctrl = CtrlEscalaRealizada()
        self.ctrl_vr = CtrlVueloRealizado()
        self.ctrl_et = CtrlEscalaTecnica()

        frame = tk.Frame(root, padx=10, pady=10)
        frame.pack()

        # ---------------------------------------------------------
        # ID Vuelo Realizado
        # ---------------------------------------------------------
        tk.Label(frame, text="ID Vuelo Realizado:").grid(row=0, column=0)
        self.id_vuelo_entry = tk.Entry(frame)
        self.id_vuelo_entry.grid(row=0, column=1)

        tk.Button(frame, text="Cargar Datos",
                  command=self.cargar_datos).grid(row=0, column=2)

        # ---------------------------------------------------------
        # Tabla Escalas Técnicas
        # ---------------------------------------------------------
        tk.Label(frame, text="Escalas Técnicas Programadas:",
                 font=("Arial", 10, "bold")).grid(row=1, column=0, columnspan=3)

        self.tree_tecnicas = ttk.Treeview(
            frame, columns=("orden", "aeropuerto"), show="headings", height=5)
        self.tree_tecnicas.heading("orden", text="Orden")
        self.tree_tecnicas.heading("aeropuerto", text="Aeropuerto")
        self.tree_tecnicas.grid(row=2, column=0, columnspan=3, pady=5)

        # ---------------------------------------------------------
        # Tabla Escalas Realizadas
        # ---------------------------------------------------------
        tk.Label(frame, text="Escalas Ya Realizadas:",
                 font=("Arial", 10, "bold")).grid(row=3, column=0, columnspan=3)

        self.tree_realizadas = ttk.Treeview(
            frame, columns=("orden", "aeropuerto"), show="headings", height=5)
        self.tree_realizadas.heading("orden", text="Orden")
        self.tree_realizadas.heading("aeropuerto", text="Aeropuerto")
        self.tree_realizadas.grid(row=4, column=0, columnspan=3, pady=5)

        # ---------------------------------------------------------
        # Formulario
        # ---------------------------------------------------------
        tk.Label(frame, text="Orden Realizada:").grid(row=5, column=0)
        self.orden_entry = tk.Entry(frame)
        self.orden_entry.grid(row=5, column=1)

        tk.Label(frame, text="Aeropuerto Escala:").grid(row=6, column=0)
        self.aeropuerto_entry = tk.Entry(frame)
        self.aeropuerto_entry.grid(row=6, column=1)

        tk.Button(frame, text="Registrar Escala",
                  command=self.registrar).grid(row=7, column=1, pady=10)

    # =================================================================
    def cargar_datos(self):
        """Carga escalas técnicas y realizadas"""
        self.tree_tecnicas.delete(*self.tree_tecnicas.get_children())
        self.tree_realizadas.delete(*self.tree_realizadas.get_children())

        id_vuelo = self.id_vuelo_entry.get().strip()
        if not id_vuelo.isdigit():
            messagebox.showerror("Error", "Debe ingresar un ID numérico.")
            return

        vuelo = self.ctrl_vr.obtener(int(id_vuelo))
        if not vuelo:
            messagebox.showerror("Error", "Vuelo Realizado no encontrado.")
            return

        num_vuelo = vuelo[1]  # (id, num_vuelo, ...)

        # ------------------- Escalas técnicas
        escalas_tecnicas = self.ctrl_et.listar(num_vuelo)
        for e in escalas_tecnicas:
            self.tree_tecnicas.insert("", tk.END, values=(e[0], e[1]))

        # ------------------- Escalas realizadas
        escalas_realizadas = self.ctrl.listar(int(id_vuelo))
        for e in escalas_realizadas:
            # (id, id_vuelo_realizado, orden, aeropuerto)
            self.tree_realizadas.insert("", tk.END, values=(e[0], e[1]))

    # =================================================================
    def registrar(self):
        """Registrar una escala realizada"""
        id_vr = self.id_vuelo_entry.get().strip()
        orden = self.orden_entry.get().strip()
        aeropuerto = self.aeropuerto_entry.get().strip()

        if not (id_vr.isdigit() and orden.isdigit()):
            messagebox.showerror("Error", "ID y Orden deben ser numéricos.")
            return

        msg = self.ctrl.registrar(int(id_vr), int(orden), aeropuerto)

        if "Error" in msg:
            messagebox.showerror("Error", msg)
        else:
            messagebox.showinfo("OK", msg)
            self.orden_entry.delete(0, tk.END)
            self.aeropuerto_entry.delete(0, tk.END)
            self.cargar_datos()
