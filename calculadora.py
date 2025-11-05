import tkinter as tk
from tkinter import messagebox, simpledialog
import numpy as np
import matplotlib.pyplot as plt
import math

def crear_matriz(nombre):
    filas = simpledialog.askinteger("Matriz", f"Ingrese el número de filas de la matriz {nombre}:")
    columnas = simpledialog.askinteger("Matriz", f"Ingrese el número de columnas de la matriz {nombre}:")
    matriz = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            valor = simpledialog.askinteger("Matriz", f"Ingrese el valor en la posición {i},{j}:")
            fila.append(valor)
        matriz.append(fila)
    return matriz

def mostrar_matriz(matriz, nombre):
    if matriz is None:
        messagebox.showinfo("Error", f"La matriz {nombre} no existe.")
    else:
        resultado = "\n".join([str(fila) for fila in matriz])
        messagebox.showinfo(f"Matriz {nombre}", resultado)

def suma_matriz():
    if MatrizA is None or MatrizB is None:
        messagebox.showinfo("Error", "Ambas matrices deben existir para sumar.")
    elif len(MatrizA) != len(MatrizB) or len(MatrizA[0]) != len(MatrizB[0]):
        messagebox.showinfo("Error", "Las matrices deben tener las mismas dimensiones.")
    else:
        MatrizC = [[MatrizA[i][j] + MatrizB[i][j] for j in range(len(MatrizA[0]))] for i in range(len(MatrizA))]
        mostrar_matriz(MatrizC, "Resultado de la Suma")

def multiplicar_matriz():
    if MatrizA is None or MatrizB is None:
        messagebox.showinfo("Error", "Ambas matrices deben existir para multiplicar.")
    elif len(MatrizA[0]) != len(MatrizB):
        messagebox.showinfo("Error", "El número de columnas de A debe ser igual al número de filas de B.")
    else:
        MatrizC = [[sum(MatrizA[i][k] * MatrizB[k][j] for k in range(len(MatrizB))) for j in range(len(MatrizB[0]))] for i in range(len(MatrizA))]
        mostrar_matriz(MatrizC, "Resultado de la Multiplicación")

def calcular_transpuesta():
    opcion = simpledialog.askstring("Matriz Transpuesta", "¿De qué matriz desea calcular la transpuesta? (A/B)")
    if opcion and opcion.upper() in ['A', 'B']:
        matriz = globals().get(f"Matriz{opcion.upper()}")
        if matriz is None:
            messagebox.showinfo("Error", f"La matriz {opcion.upper()} no existe.")
        else:
            transpuesta = np.transpose(matriz)
            resultado = "\n".join([str(fila) for fila in transpuesta])
            messagebox.showinfo(f"Transpuesta de {opcion.upper()}", resultado)
    else:
        messagebox.showwarning("Error", "Debe ingresar A o B.")

def datos_ecuacion_lineal():
    while True:
        m = simpledialog.askfloat("Función Lineal", "Ingrese la pendiente (m), que no sea 0:")
        if m is None or m == 0:
            messagebox.showwarning("Error", "La pendiente no puede ser 0.")
        else:
            break
    b = simpledialog.askfloat("Función Lineal", "Ingrese el valor de b:")
    funcion_lineal(m, b)

def funcion_lineal(m, b):
    resultado = f"Ecuación: y = {m}x + {b}\nPendiente: {m}\n"
    resultado += "Creciente" if m > 0 else "Decreciente"
    angulo = math.degrees(math.atan(m))
    resultado += f"\nÁngulo de inclinación: {angulo:.2f}°\n"
    resultado += "Paridad: Impar" if b == 0 else "Paridad: Ni par ni impar"
    resultado += "\nDominio: (-∞, ∞)\nRango: (-∞, ∞)"
    messagebox.showinfo("Análisis Función Lineal", resultado)

def datos_ecuacion_cuadratica():
    while True:
        a = simpledialog.askfloat("Función Cuadrática", "Ingrese el valor de a (que no sea 0):")
        if a is None or a == 0:
            messagebox.showwarning("Error", "El valor de 'a' no puede ser 0.")
        else:
            break
    b = simpledialog.askfloat("Función Cuadrática", "Ingrese el valor de b:")
    c = simpledialog.askfloat("Función Cuadrática", "Ingrese el valor de c:")
    funcion_cuadratica(a, b, c)

def funcion_cuadratica(a, b, c):
    x_vertice = -b / (2 * a)
    y_vertice = a * x_vertice**2 + b * x_vertice + c
    resultado = f"Ecuación: y = {a}x² + {b}x + {c}\nVértice: ({x_vertice:.2f}, {y_vertice:.2f})\n"
    resultado += "Rango: [{:.2f}, ∞)".format(y_vertice) if a > 0 else "Rango: (-∞, {:.2f}]".format(y_vertice)
    messagebox.showinfo("Análisis Función Cuadrática", resultado)

def graficar_trigonometrica():
    while True:
        x_min = simpledialog.askfloat("Funciones Trigonométricas", "Ingrese el valor mínimo del intervalo:")
        x_max = simpledialog.askfloat("Funciones Trigonométricas", "Ingrese el valor máximo del intervalo:")
        num_puntos = simpledialog.askinteger("Funciones Trigonométricas", "Ingrese la cantidad de puntos (mínimo 100):")
        if num_puntos < 100:
            messagebox.showwarning("Error", "Debe ingresar al menos 100 puntos.")
            continue
        break
    x = np.linspace(x_min, x_max, num_puntos)
    plt.figure(figsize=(10, 6))
    plt.subplot(3, 1, 1)
    plt.plot(x, np.sin(x), label='sin(x)', color='blue')
    plt.legend()
    plt.subplot(3, 1, 2)
    plt.plot(x, np.cos(x), label='cos(x)', color='green')
    plt.legend()
    plt.subplot(3, 1, 3)
    plt.plot(x, np.tan(x), label='tan(x)', color='red')
    plt.ylim(-10, 10)
    plt.legend()
    plt.show()

def salir():
    root.destroy()

# Interfaz gráfica
root = tk.Tk()
titulo = tk.Label(root, text="Proyecto integrador Matemáticas y Álgebra\nRealizado por Mauricio Lema\nPUCETEC", font=("Arial", 12, "bold"), bg="blue")
titulo.pack(pady=10)

root.title("Calculadora Matemática")

tk.Button(root, text="Crear Matriz A", command=lambda: globals().update({'MatrizA': crear_matriz('A')}), width=20, height=2).pack()
tk.Button(root, text="Crear Matriz B", command=lambda: globals().update({'MatrizB': crear_matriz('B')}), width=20, height=2).pack()
tk.Button(root, text="Mostrar Matriz A", command=lambda: mostrar_matriz(globals().get('MatrizA'), 'A'), width=20, height=2).pack()
tk.Button(root, text="Mostrar Matriz B", command=lambda: mostrar_matriz(globals().get('MatrizB'), 'B'), width=20, height=2).pack()
tk.Button(root, text="Sumar Matrices", command=suma_matriz, width=20, height=2, bg="green", fg="white").pack()
tk.Button(root, text="Multiplicar Matrices", command=multiplicar_matriz, width=20, height=2, bg="orange", fg="white").pack()
tk.Button(root, text="Matriz Transpuesta", command=calcular_transpuesta, width=20, height=2, bg="yellow", fg="black").pack()
tk.Button(root, text="Función Lineal", command=datos_ecuacion_lineal, width=20, height=2, bg="blue", fg="white").pack()
tk.Button(root, text="Función Cuadrática", command=datos_ecuacion_cuadratica, width=20, height=2, bg="yellow", fg="black").pack()
tk.Button(root, text="Funciones Trigonométricas", command=graficar_trigonometrica, width=20, height=2, bg="blue", fg="white").pack()
tk.Button(root, text="Salir", command=salir, width=20, height=2, bg="red", fg="white").pack()

root.mainloop()



