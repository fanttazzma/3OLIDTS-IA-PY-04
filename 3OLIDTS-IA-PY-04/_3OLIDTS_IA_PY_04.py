import tkinter as tk
from tkinter import messagebox

# Función para guardar la información en un archivo TXT
def guardar_datos():
    nombre = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    telefono = tbTelefono.get()
    estatura = tbEstatura.get()
    genero = var_genero.get()

    if nombre == "" or apellidos == "" or edad == "" or telefono == "" or estatura == "" or genero == "":
        messagebox.showwarning("Advertencia", "Todos los campos son obligatorios.")
        return

    with open("registro.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"Nombre: {nombre}\n")
        archivo.write(f"Apellidos: {apellidos}\n")
        archivo.write(f"Edad: {edad}\n")
        archivo.write(f"Teléfono: {telefono}\n")
        archivo.write(f"Estatura: {estatura}\n")
        archivo.write(f"Género: {genero}\n")
        archivo.write("="*40 + "\n")

    messagebox.showinfo("Éxito", "Datos guardados en registro.txt")
    limpiar_campos()

# Función para limpiar campos
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    var_genero.set("")

# Crear la ventana
ventana = tk.Tk()
ventana.title("Formulario de Registro")
ventana.geometry("400x400")

# Variables
var_genero = tk.StringVar()

# Labels y TextBox
tk.Label(ventana, text="Nombre:").pack()
tbNombre = tk.Entry(ventana)
tbNombre.pack()

tk.Label(ventana, text="Apellidos:").pack()
tbApellidos = tk.Entry(ventana)
tbApellidos.pack()

tk.Label(ventana, text="Edad:").pack()
tbEdad = tk.Entry(ventana)
tbEdad.pack()

tk.Label(ventana, text="Teléfono:").pack()
tbTelefono = tk.Entry(ventana)
tbTelefono.pack()

tk.Label(ventana, text="Estatura (m):").pack()
tbEstatura = tk.Entry(ventana)
tbEstatura.pack()

tk.Label(ventana, text="Género:").pack()
tk.Radiobutton(ventana, text="Masculino", variable=var_genero, value="Masculino").pack()
tk.Radiobutton(ventana, text="Femenino", variable=var_genero, value="Femenino").pack()

# Botones
tk.Button(ventana, text="Guardar", command=guardar_datos).pack(pady=5)
tk.Button(ventana, text="Limpiar", command=limpiar_campos).pack(pady=5)

# Iniciar ventana
ventana.mainloop()
