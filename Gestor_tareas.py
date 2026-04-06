import tkinter as tk

# Función para agregar tarea
def agregar_tarea(event=None):
    tarea = entrada.get()
    if tarea != "":
        lista.insert(tk.END, tarea)
        entrada.delete(0, tk.END)

# Función para marcar como completada
def completar_tarea(event=None):
    seleccion = lista.curselection()
    if seleccion:
        tarea = lista.get(seleccion)
        # Evitar duplicar ✔
        if "✔" not in tarea:
            lista.delete(seleccion)
            lista.insert(seleccion, "✔ " + tarea)

# Función para eliminar tarea
def eliminar_tarea(event=None):
    seleccion = lista.curselection()
    if seleccion:
        lista.delete(seleccion)

# Función para cerrar la aplicación
def cerrar_app(event=None):
    ventana.destroy()

# Ventana principal
ventana = tk.Tk()
ventana.title("Gestor de Tareas")

# Campo de entrada
entrada = tk.Entry(ventana, width=40)
entrada.pack(pady=5)

# Botones
btn_agregar = tk.Button(ventana, text="Agregar", command=agregar_tarea)
btn_agregar.pack(pady=2)

btn_completar = tk.Button(ventana, text="Completar", command=completar_tarea)
btn_completar.pack(pady=2)

btn_eliminar = tk.Button(ventana, text="Eliminar", command=eliminar_tarea)
btn_eliminar.pack(pady=2)

# Lista de tareas
lista = tk.Listbox(ventana, width=50)
lista.pack(pady=10)

# Atajos de teclado
ventana.bind("<Return>", agregar_tarea)   # Enter
ventana.bind("c", completar_tarea)        # tecla c
ventana.bind("<Delete>", eliminar_tarea)  # Delete
ventana.bind("<Escape>", cerrar_app)      # Escape

# Ejecutar programa
ventana.mainloop()