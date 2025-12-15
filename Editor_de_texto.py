import tkinter as tk
from tkinter import simpledialog
from tkinter import messagebox
from tkinter import filedialog
import os
import subprocess

import os
CARPETA_SCRIPT = os.path.dirname(os.path.abspath(__file__))

# === Configuración de la ventana principal ===
ventana = tk.Tk()
ventana.title("Edit-Text")
ancho_de_pantalla = ventana.winfo_screenwidth()
alto_de_pantalla = ventana.winfo_screenheight()
ventana.geometry(f"{ancho_de_pantalla}x{alto_de_pantalla}")
ventana.rowconfigure(0, weight=1)
ventana.columnconfigure(0, weight=1)

# === Contenedor principal ===
contenedor = tk.Frame(ventana)
contenedor.grid(row=0, column=0, sticky="nsew")
contenedor.columnconfigure(0, weight=1)
contenedor.rowconfigure(0, weight=0)
contenedor.rowconfigure(1, weight=1)

# === Barra del nombre del programa ===
barra_de_nombre = tk.Frame(contenedor)
barra_de_nombre.grid(row=0, column=0, sticky="nsew")
barra_de_nombre.columnconfigure(0, weight=1)
barra_de_nombre.rowconfigure(0, weight=1)

# === Nombre del programa ===
titulo = tk.Label(barra_de_nombre, text="Edit-Text", font=("Arial", 24, "bold"), fg="#BA124A")
titulo.grid(row=0, column=0, sticky="n")

# === Área de contenido ===
area_de_contenido = tk.Frame(contenedor)
area_de_contenido.grid(row=1, column=0, sticky="nsew")
area_de_contenido.columnconfigure(0, weight=1)
area_de_contenido.rowconfigure(0, weight=1)

# === Cuadro que contiene el menú ===
cuadro_menu = tk.Frame(area_de_contenido, bd=2, relief="solid", padx=70, pady=70, bg="#4FE5E0")
cuadro_menu.grid(row=0, column=0, pady=200)

# === Botones del menú dentro del cuadro ===
btn_crear = tk.Button(cuadro_menu, text="Crear Archivo", width=20)
btn_guardar = tk.Button(cuadro_menu, text="Guardar Registro", width=20)
btn_leer = tk.Button(cuadro_menu, text="Leer Archivo", width=20)
btn_actualizar = tk.Button(cuadro_menu, text="Actualizar Nombre", width=20)
btn_cerrar = tk.Button(cuadro_menu, text="Cerrar", width=20)

# === Posicionar los botones dentro del cuadro ===
btn_crear.pack(pady=5)
btn_guardar.pack(pady=5)
btn_leer.pack(pady=5)
btn_actualizar.pack(pady=5)
btn_cerrar.pack(pady=5)

# === Definir las acciones de los botones ===
archivo_actual = None 

def crear_archivo():
    global archivo_actual
    ruta = filedialog.asksaveasfilename(title="Crear Archivo", defaultextension=".txt", filetypes=[("Archivos de texto", "*.txt")])
    if ruta:
        with open(ruta, "w") as archivo:
            archivo.write("")
        archivo_actual = ruta  
        messagebox.showinfo("Éxito", f"Archivo creado en:\n{ruta}")

def guardar_registro():
    global archivo_actual
    if not archivo_actual:
        messagebox.showwarning("Advertencia", "Primero debe crear o seleccionar un archivo")
        return
    nombre = simpledialog.askstring("Registro", "Nombre:")
    matricula = simpledialog.askstring("Registro", "Matrícula:")
    correo = simpledialog.askstring("Registro", "Correo Electrónico:")
    telefono = simpledialog.askstring("Registro", "Teléfono:")

    with open(archivo_actual, "a") as archivo:
        archivo.write(f"NOMBRE: {nombre}\n")
        archivo.write(f"MATRICULA: {matricula}\n")
        archivo.write(f"CORREO: {correo}\n")
        archivo.write(f"TELEFONO: {telefono}\n\n")

    messagebox.showinfo("Éxito", f"Registro guardado en:\n{archivo_actual}")


def leer_archivo():
    ruta = filedialog.askopenfilename(
        title="Seleccionar archivo",
        filetypes=[("Archivos de texto", "*.txt")]
    )
    if ruta:
        try:
            with open(ruta, "r") as archivo:
                contenido = archivo.read()
            
            ventana_edicion = tk.Toplevel()
            ventana_edicion.title(f"Editar {os.path.basename(ruta)}")
            
            text_area = tk.Text(ventana_edicion, wrap="word")
            text_area.pack(expand=True, fill="both")
            text_area.insert("1.0", contenido)

            def guardar_cambios():
                with open(ruta, "w") as archivo:
                    archivo.write(text_area.get("1.0", "end-1c"))
                messagebox.showinfo("Éxito", "Cambios guardados")
            
            boton_guardar = tk.Button(ventana_edicion, text="Guardar cambios", command=guardar_cambios)
            boton_guardar.pack(pady=5)
            
        except FileNotFoundError:
            messagebox.showerror("Error", "Archivo no encontrado")

def actualizar_nombre():
    nombre_archivo = simpledialog.askstring("Actualizar Nombre", "Ingrese el nombre del archivo:")
    if nombre_archivo:
        nombre_viejo = simpledialog.askstring("Actualizar Nombre", "Nombre a buscar:")
        nombre_nuevo = simpledialog.askstring("Actualizar Nombre", "Nuevo nombre:")

        try:
            with open(nombre_archivo + ".txt", "r") as archivo:
                contenido = archivo.read()
            contenido_actualizado = contenido.replace(f"NOMBRE: {nombre_viejo}", f"NOMBRE: {nombre_nuevo}")
            with open(nombre_archivo + ".txt", "w") as archivo:
                archivo.write(contenido_actualizado)
            messagebox.showinfo("Éxito", "Nombre actualizado")
        except FileNotFoundError:
            messagebox.showerror("Error", "Archivo no encontrado")

def cerrar_aplicacion():
    ventana.destroy()
    
    
# === Conexión de las funciones y los botones ===
btn_crear.config(command=crear_archivo)
btn_guardar.config(command=guardar_registro)
btn_leer.config(command=leer_archivo)
btn_actualizar.config(command=actualizar_nombre)
btn_cerrar.config(command=cerrar_aplicacion)

ventana.mainloop()
