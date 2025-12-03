"""
main.py
Este archivo ejecuta el menú principal.
Integra los módulos de Prim, Kruskal, Dijkstra y Huffman, cargando datos desde archivos
y genera las salidas gráficas y por consola correspondientes.
"""

from src.Prim import EjecutarPrim
from src.Kruskal import EjecutarKruskal
from src.Dijkstra import EjecutarDijkstra
from src.Huffman import EjecutarHuffman
import csv
import os
import time

def CargarGrafoDesdeCSV(ruta):
    """
    La función lee un archivo CSV que representa un grafo ponderado y no dirigido.
    El archivo debe tener 3 columnas: nodo1, nodo2, peso.

    Parámetros:
    - ruta (str): Ruta del archivo CSV.

    Retorna:
    - dict: Grafo como diccionario de adyacencias, o None si no se encuentra el archivo.
    """
    grafo = {}
    try:
        with open(ruta, newline='') as archivo:
            lector = csv.reader(archivo)
            next(lector)  # Saltamos el encabezado
            for fila in lector:
                if len(fila) != 3:
                    continue
                nodo1, nodo2, peso = fila[0], fila[1], int(fila[2])
                if nodo1 not in grafo:
                    grafo[nodo1] = []
                if nodo2 not in grafo:
                    grafo[nodo2] = []
                grafo[nodo1].append((nodo2, peso))
                grafo[nodo2].append((nodo1, peso))  # Grafo no dirigido
        return grafo
    except FileNotFoundError:
        print("Archivo de grafo no encontrado.")
        return None

def CargarTexto(ruta):
    """
    La función lee el contenido de un archivo de texto, usado para el árbol de Huffman.

    Parámetros:
    - ruta (str): Ruta del archivo TXT.

    Retorna:
    - str: Texto leído o cadena vacía si no existe el archivo.
    """
    try:
        with open(ruta, "r", encoding="utf-8") as archivo:
            return archivo.read()
    except FileNotFoundError:
        print("Archivo de texto no encontrado.")
        return ""

def MostrarMenu():
    """
    Imprime el menú principal
    """
    print("\n--- Proyecto Final: Analís de Algoritmos ---")
    print("1. Algoritmo de Prim")
    print("2. Algoritmo de Kruskal")
    print("3. Algoritmo de Dijkstra")
    print("4. Árbol de Huffman")
    print("5. Salir")

def EjecutarOpcion():
    """
    La fucnión controla la lógica del menú, carga archivos necesarios y ejecuta
    el algoritmo correspondiente según la opción seleccionada por el usuario.
    """
    while True:
        MostrarMenu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            grafo = CargarGrafoDesdeCSV("data/grafo.csv")
            if grafo:
                inicio = time.time()
                EjecutarPrim(grafo)
                print(f"Tiempo: {time.time() - inicio:.4f} s")
        elif opcion == "2":
            grafo = CargarGrafoDesdeCSV("data/grafo.csv")
            if grafo:
                inicio = time.time()
                EjecutarKruskal(grafo)
                print(f"Tiempo: {time.time() - inicio:.4f} s")
        elif opcion == "3":
            grafo = CargarGrafoDesdeCSV("data/grafo.csv")
            if grafo:
                nodo_inicio = input("Ingrese el nodo de inicio: ").strip()
                if nodo_inicio not in grafo:
                    print("Nodo inválido.")
                    continue
                inicio = time.time()
                EjecutarDijkstra(grafo, nodo_inicio)
                print(f"Tiempo: {time.time() - inicio:.4f} s")
        elif opcion == "4":
            texto = CargarTexto("data/texto.txt")
            if texto:
                inicio = time.time()
                EjecutarHuffman(texto)
                print(f"Tiempo: {time.time() - inicio:.4f} s")
        elif opcion == "5":
            print("Saliendo del programa")
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    EjecutarOpcion()
