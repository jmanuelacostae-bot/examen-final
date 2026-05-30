import sqlite3
import tkinter as tk
from tkinter import messagebox

# ---------------------------
# BASE DE DATOS
# ---------------------------
conn = sqlite3.connect("videojuegos.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS videojuegos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    plataforma TEXT NOT NULL,
    genero TEXT NOT NULL,
    precio REAL NOT NULL
)
""")
conn.commit()


# ---------------------------
# FUNCIONES CRUD
# ---------------------------
def limpiar_campos():
    entry_nombre.delete(0, tk.END)
    entry_plataforma.delete(0, tk.END)
    entry_genero.delete(0, tk.END)
    entry_precio.delete(0, tk.END)


def mostrar_videojuegos():
    lista.delete(0, tk.END)
    cursor.execute("SELECT * FROM videojuegos")
    for row in cursor.fetchall():
        lista.insert(tk.END, row)


def agregar_videojuego():
    if entry_nombre.get() == "" or entry_plataforma.get() == "" or entry_genero.get() == "" or entry_precio.get() == "":
        messagebox.showwarning("Error", "Todos los campos son obligatorios")
        return

    cursor.execute("""
        INSERT INTO videojuegos (nombre, plataforma, genero, precio)
        VALUES (?, ?, ?, ?)
    """, (
        entry_nombre.get(),
        entry_plataforma.get(),
        entry_genero.get(),
        float(entry_precio.get())
    ))
    conn.commit()
    mostrar_videojuegos()
    limpiar_campos()


def seleccionar(event):
    try:
        item = lista.get(lista.curselection())
        limpiar_campos()

        entry_nombre.insert(0, item[1])
        entry_plataforma.insert(0, item[2])
        entry_genero.insert(0, item[3])
        entry_precio.insert(0, item[4])
    except:
        pass


def eliminar_videojuego():
    try:
        item = lista.get(lista.curselection())
        cursor.execute("DELETE FROM videojuegos WHERE id=?", (item[0],))
        conn.commit()
        mostrar_videojuegos()
        limpiar_campos()
    except:
        messagebox.showwarning("Error", "Selecciona un videojuego")


def actualizar_videojuego():
    try:
        item = lista.get(lista.curselection())

        cursor.execute("""
            UPDATE videojuegos
            SET nombre=?, plataforma=?, genero=?, precio=?
            WHERE id=?
        """, (
            entry_nombre.get(),
            entry_plataforma.get(),
            entry_genero.get(),
            float(entry_precio.get()),
            item[0]
        ))

        conn.commit()
        mostrar_videojuegos()
        limpiar_campos()

    except:
        messagebox.showwarning("Error", "Selecciona un videojuego")


# ---------------------------
# INTERFAZ GRÁFICA
# ---------------------------
ventana = tk.Tk()
ventana.title("CRUD Videojuegos - SQLite + Tkinter")
ventana.geometry("600x400")

# Labels y entradas
tk.Label(ventana, text="Nombre").grid(row=0, column=0)
tk.Label(ventana, text="Plataforma").grid(row=1, column=0)
tk.Label(ventana, text="Género").grid(row=2, column=0)
tk.Label(ventana, text="Precio").grid(row=3, column=0)

entry_nombre = tk.Entry(ventana)
entry_plataforma = tk.Entry(ventana)
entry_genero = tk.Entry(ventana)
entry_precio = tk.Entry(ventana)

entry_nombre.grid(row=0, column=1)
entry_plataforma.grid(row=1, column=1)
entry_genero.grid(row=2, column=1)
entry_precio.grid(row=3, column=1)

# Botones
tk.Button(ventana, text="Agregar", command=agregar_videojuego).grid(row=4, column=0)
tk.Button(ventana, text="Actualizar", command=actualizar_videojuego).grid(row=4, column=1)
tk.Button(ventana, text="Eliminar", command=eliminar_videojuego).grid(row=4, column=2)
tk.Button(ventana, text="Mostrar", command=mostrar_videojuegos).grid(row=4, column=3)

# Lista
lista = tk.Listbox(ventana, width=70)
lista.grid(row=5, column=0, columnspan=4)
lista.bind("<<ListboxSelect>>", seleccionar)

mostrar_videojuegos()

ventana.mainloop()

# cerrar conexión al salir
conn.close()