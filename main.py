import tkinter as tk
from servicios.tarea_servicio import Tareaservicio
from ui.app_tkinter import TodoApp

if __name__ == "__main__":
    root = tk.Tk()
    servicio = Tareaservicio()
    app = TodoApp(root, servicio)
    root.mainloop()