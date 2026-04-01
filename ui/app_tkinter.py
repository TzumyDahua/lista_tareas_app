import tkinter as tk
from tkinter import messagebox

class TodoApp:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio
        self.root.title("Lista de Tareas Pro - Semana 16")
        self.root.geometry("450x500")  # Ventana más amplia y cómoda
        self.root.configure(bg="#f0f0f0") # Color de fondo suave

        # --- TÍTULO ---
        tk.Label(root, text="Mis Tareas Diarias", font=("Arial", 16, "bold"), bg="#f0f0f0", fg="#333").pack(pady=15)

        # --- ENTRADA DE TEXTO ---
        self.entry = tk.Entry(root, font=("Arial", 12), width=30, borderwidth=2, relief="groove")
        self.entry.pack(pady=5, ipady=3) # ipady le da altura interna a la caja de texto
        self.entry.focus_set()

        # --- LISTA DE TAREAS ---
        # Usamos un frame para que la lista tenga un margen elegante
        list_frame = tk.Frame(root, bg="#f0f0f0")
        list_frame.pack(pady=15)
        
        self.listbox = tk.Listbox(list_frame, font=("Arial", 11), width=45, height=10, 
                                  selectbackground="#a6a6a6", borderwidth=0, highlightthickness=1)
        self.listbox.pack()

        # --- CONTENEDOR DE BOTONES (Aquí está el truco para que no se vea feo) ---
        btn_frame = tk.Frame(root, bg="#f0f0f0")
        btn_frame.pack(pady=20)

        # Botones con colores y espacio (padx) entre ellos
        self.btn_add = tk.Button(btn_frame, text="Añadir (Enter)", command=self.add_task, 
                                 bg="#4CAF50", fg="white", width=12, font=("Arial", 9, "bold"))
        self.btn_add.pack(side=tk.LEFT, padx=5)

        self.btn_comp = tk.Button(btn_frame, text="Completar (C)", command=self.complete_task, 
                                  bg="#2196F3", fg="white", width=12, font=("Arial", 9, "bold"))
        self.btn_comp.pack(side=tk.LEFT, padx=5)

        self.btn_del = tk.Button(btn_frame, text="Eliminar (Del)", command=self.delete_task, 
                                 bg="#f44336", fg="white", width=12, font=("Arial", 9, "bold"))
        self.btn_del.pack(side=tk.LEFT, padx=5)

        # --- ATAJOS DE TECLADO ---
        self.root.bind('<Return>', lambda e: self.add_task())
        self.root.bind('<Delete>', lambda e: self.delete_task())
        self.root.bind('<c>', lambda e: self.complete_task())
        self.root.bind('<C>', lambda e: self.complete_task())
        self.root.bind('<Escape>', lambda e: root.quit())

    def add_task(self):
        desc = self.entry.get().strip()
        if desc:
            self.servicio.agregar_tarea(desc)
            self.entry.delete(0, tk.END)
            self.update_list()
        else:
            messagebox.showwarning("Aviso", "Por favor, escribe una tarea.")

    def complete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.servicio.marcar_completada(index)
            self.update_list()
        except IndexError:
            messagebox.showwarning("Atención", "Selecciona una tarea para marcar como completada.")

    def delete_task(self):
        try:
            index = self.listbox.curselection()[0]
            self.servicio.eliminar_tarea(index)
            self.update_list()
        except IndexError:
            messagebox.showwarning("Atención", "Selecciona una tarea para eliminar.")

    def update_list(self):
        self.listbox.delete(0, tk.END)
        for tarea in self.servicio.tareas:
            estado = " [✔] " if tarea.completada else " [ ] "
            self.listbox.insert(tk.END, f"{estado} {tarea.descripcion}")
            if tarea.completada:
                self.listbox.itemconfig(tk.END, fg="gray")