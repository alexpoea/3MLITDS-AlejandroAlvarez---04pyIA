import tkinter as tk
from tkinter import messagebox


# ---------------- FUNCIONES ---------------- #
def limpiar_campos():
    """Limpia todos los campos del formulario"""
    for entry in entradas.values():
        entry.delete(0, tk.END)
    var_genero.set(0)


def guardar_valores():
    """Guarda los datos ingresados en un archivo de texto"""
    # Obtener valores
    nombre = entradas["Nombre"].get().strip()
    apellidos = entradas["Apellidos"].get().strip()
    edad = entradas["Edad"].get().strip()
    estatura = entradas["Estatura"].get().strip()
    telefono = entradas["Telefono"].get().strip()

    # Validacion: verificar que no esten vacios
    if not nombre or not apellidos or not edad or not estatura or not telefono:
        messagebox.showwarning("Atencion", "Por favor completa todos los campos.")
        return

    # Obtener el genero
    genero = "Masculino" if var_genero.get() == 1 else "Femenino" if var_genero.get() == 2 else "No especificado"

    # Crear cadena con los datos
    datos = (
        f"Nombres: {nombre}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anos\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}"
    )

    # Guardar en archivo
    with open("3020240Datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n" + "-" * 40 + "\n")

    # Confirmacion al usuario
    messagebox.showinfo("Informacion", "Datos guardados con exito:\n\n" + datos)

    # Limpiar despues de guardar
    limpiar_campos()


# ---------------- VENTANA PRINCIPAL ---------------- #
ventana = tk.Tk()
ventana.geometry("400x450")
ventana.title("Formulario V2")
ventana.resizable(False, False)

# Diccionario para guardar las entradas
entradas = {}

# Variables
var_genero = tk.IntVar()

# ---------------- FORMULARIO ---------------- #
labels = ["Nombre", "Apellidos", "Telefono", "Edad", "Estatura"]
for i, texto in enumerate(labels):
    tk.Label(ventana, text=f"{texto}:", font=("Arial", 11)).grid(row=i, column=0, padx=10, pady=5, sticky="w")
    entrada = tk.Entry(ventana, width=30)
    entrada.grid(row=i, column=1, padx=10, pady=5)
    entradas[texto] = entrada

# Genero
tk.Label(ventana, text="Genero:", font=("Arial", 11)).grid(row=len(labels), column=0, padx=10, pady=5, sticky="w")
rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1)
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2)
rbHombre.grid(row=len(labels), column=1, sticky="w")
rbMujer.grid(row=len(labels)+1, column=1, sticky="w")

# Botones
btnGuardar = tk.Button(ventana, text="Guardar", command=guardar_valores, width=15, bg="lightgreen")
btnBorrar = tk.Button(ventana, text="Borrar", command=limpiar_campos, width=15, bg="lightcoral")
btnGuardar.grid(row=len(labels)+2, column=0, padx=10, pady=15)
btnBorrar.grid(row=len(labels)+2, column=1, padx=10, pady=15)

# ---------------- INICIAR ---------------- #
ventana.mainloop()

