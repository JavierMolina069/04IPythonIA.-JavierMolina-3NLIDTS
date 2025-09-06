
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

def limpiar_campos():
    entry_nombre.delete(0, tk.END)
    entry_apellido.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    entry_estatura.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    combo_genero.set('Selecciona')

def guardar_datos():
    nombre = entry_nombre.get().strip()
    apellido = entry_apellido.get().strip()
    edad = entry_edad.get().strip()
    estatura = entry_estatura.get().strip()
    telefono = entry_telefono.get().strip()
    genero = combo_genero.get()

    if not (nombre and apellido and edad and estatura and telefono and genero != 'Selecciona'):
        messagebox.showwarning("Campos incompletos", "Por favor, completa todos los campos.")
        return

    datos = (
        f"Nombre: {nombre}\n"
        f"Apellido: {apellido}\n"
        f"Edad: {edad}\n"
        f"Estatura: {estatura}\n"
        f"Teléfono: {telefono}\n"
        f"Género: {genero}"
    )

    # Mostrar datos en messagebox
    messagebox.showinfo("Datos del usuario", datos)

    # Guardar datos en archivo txt UTF-8
    with open("usuario_registrado.txt", "a", encoding="utf-8") as f:
        f.write(datos + "\n" + "-"*40 + "\n")

    limpiar_campos()

# Configuración de la ventana principal
root = tk.Tk()
root.title("Formulario de Registro de Usuario")
root.geometry("400x500")
root.configure(bg="#f5f6fa")

# Estilo
style = ttk.Style()
style.theme_use('clam')
style.configure('TLabel', background='#f5f6fa', font=('Segoe UI', 12))
style.configure('TEntry', font=('Segoe UI', 12))
style.configure('TButton', font=('Segoe UI', 12, 'bold'), background='#00a8ff', foreground='white')
style.map('TButton', background=[('active', '#0097e6')])

# Título
titulo = ttk.Label(root, text="Registro de Usuario", font=('Segoe UI', 18, 'bold'), background='#f5f6fa', foreground='#273c75')
titulo.pack(pady=20)

# Campos
frame = tk.Frame(root, bg="#f5f6fa")
frame.pack(pady=10)

ttk.Label(frame, text="Nombre:").grid(row=0, column=0, sticky='w', pady=5, padx=10)
entry_nombre = ttk.Entry(frame, width=30)
entry_nombre.grid(row=0, column=1, pady=5)

ttk.Label(frame, text="Apellido:").grid(row=1, column=0, sticky='w', pady=5, padx=10)
entry_apellido = ttk.Entry(frame, width=30)
entry_apellido.grid(row=1, column=1, pady=5)

ttk.Label(frame, text="Edad:").grid(row=2, column=0, sticky='w', pady=5, padx=10)
entry_edad = ttk.Entry(frame, width=30)
entry_edad.grid(row=2, column=1, pady=5)

ttk.Label(frame, text="Estatura (cm):").grid(row=3, column=0, sticky='w', pady=5, padx=10)
entry_estatura = ttk.Entry(frame, width=30)
entry_estatura.grid(row=3, column=1, pady=5)

ttk.Label(frame, text="Teléfono:").grid(row=4, column=0, sticky='w', pady=5, padx=10)
entry_telefono = ttk.Entry(frame, width=30)
entry_telefono.grid(row=4, column=1, pady=5)

ttk.Label(frame, text="Género:").grid(row=5, column=0, sticky='w', pady=5, padx=10)
combo_genero = ttk.Combobox(frame, values=["Masculino", "Femenino", "Otro"], state="readonly", width=28)
combo_genero.grid(row=5, column=1, pady=5)
combo_genero.set('Selecciona')

# Botones
frame_botones = tk.Frame(root, bg="#f5f6fa")
frame_botones.pack(pady=20)

btn_guardar = ttk.Button(frame_botones, text="Guardar", command=guardar_datos)
btn_guardar.grid(row=0, column=0, padx=20)

btn_limpiar = ttk.Button(frame_botones, text="Limpiar", command=limpiar_campos)
btn_limpiar.grid(row=0, column=1, padx=20)

root.mainloop()
