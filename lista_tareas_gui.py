import tkinter as tk
from tkinter import messagebox

# Lista para almacenar tareas
tareas = []

# -----------------------------
# FUNCIONES (Manejadores de eventos)
# -----------------------------

def añadir_tarea(event=None):
    """Agrega una nueva tarea a la lista"""
    tarea = entrada.get()

    if tarea != "":
        tareas.append({"texto": tarea, "completada": False})
        actualizar_lista()
        entrada.delete(0, tk.END)
    else:
        messagebox.showwarning("Advertencia", "Escribe una tarea")

def marcar_completada():
    """Marca una tarea como completada"""
    try:
        indice = lista.curselection()[0]
        tareas[indice]["completada"] = True
        actualizar_lista()
    except:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")

def eliminar_tarea():
    """Elimina una tarea seleccionada"""
    try:
        indice = lista.curselection()[0]
        tareas.pop(indice)
        actualizar_lista()
    except:
        messagebox.showwarning("Advertencia", "Selecciona una tarea")

def actualizar_lista():
    """Actualiza la interfaz visual"""
    lista.delete(0, tk.END)

    for tarea in tareas:
        texto = tarea["texto"]
        if tarea["completada"]:
            texto += " ✔ (Completada)"
        lista.insert(tk.END, texto)

def doble_click(event):
    """Evento opcional: doble clic para completar"""
    marcar_completada()

# -----------------------------
# INTERFAZ GRÁFICA
# -----------------------------

ventana = tk.Tk()
ventana.title("Lista de Tareas")
ventana.geometry("400x400")

# Campo de entrada
entrada = tk.Entry(ventana, width=30)
entrada.pack(pady=10)

# Evento de teclado (Enter)
entrada.bind("<Return>", añadir_tarea)

# Botones
btn_añadir = tk.Button(ventana, text="Añadir Tarea", command=añadir_tarea)
btn_añadir.pack(pady=5)

btn_completar = tk.Button(ventana, text="Marcar como Completada", command=marcar_completada)
btn_completar.pack(pady=5)

btn_eliminar = tk.Button(ventana, text="Eliminar Tarea", command=eliminar_tarea)
btn_eliminar.pack(pady=5)

# Lista de tareas
lista = tk.Listbox(ventana, width=50, height=10)
lista.pack(pady=10)

# Evento de mouse (doble clic)
lista.bind("<Double-Button-1>", doble_click)

# Ejecutar aplicación
ventana.mainloop()