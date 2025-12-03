"""
Este codigo implementa el algoritmo de codificación de Huffman a partir de un texto.
Genera la tabla de frecuencias, los códigos binarios de cada carácter y representa
el árbol gráficamente. También guarda las evidencias como imágenes en PNG.
"""

import heapq
from collections import Counter
import matplotlib.pyplot as plt
import os


def EjecutarHuffman(texto):
    """
    Genera la codificación Huffman a partir del texto ingresado, imprime resultados
    por consola y guarda dos imágenes:
    - Frecuencia de caracteres (barras)
    - Árbol de Huffman

    Parámetros:
    - texto (str): Texto de entrada para generar la codificación Huffman.
    """
    if not texto:
        print("Texto vacío, no se puede procesar.")
        return

    # Paso 1: Contar frecuencias
    frecuencias = Counter(texto)

    print("\nFrecuencias de caracteres:")
    for letra, freq in frecuencias.items():
        print(f"{letra}: {freq}")

    # Paso 2: Gráfica de frecuencias
    plt.figure(figsize=(8, 5))
    plt.bar(frecuencias.keys(), frecuencias.values(), color='purple', alpha=0.7)
    plt.title("Frecuencias de caracteres")
    plt.xlabel("Caracteres")
    plt.ylabel("Frecuencia")
    plt.tight_layout()
    os.makedirs("docs/evidencias", exist_ok=True)
    plt.savefig("docs/evidencias/huffman_freq.png")
    plt.close()

    # Paso 3: Crear heap inicial
    heap = [[peso, [simbolo, ""]] for simbolo, peso in frecuencias.items()]
    heapq.heapify(heap)

    # Paso 4: Construir el árbol
    while len(heap) > 1:
        lo = heapq.heappop(heap)
        hi = heapq.heappop(heap)
        for par in lo[1:]:
            par[1] = '0' + par[1]
        for par in hi[1:]:
            par[1] = '1' + par[1]
        heapq.heappush(heap, [lo[0] + hi[0]] + lo[1:] + hi[1:])

    # Paso 5: Obtener los códigos Huffman
    codigo_huffman = sorted(heapq.heappop(heap)[1:], key=lambda p: (len(p[1]), p[0]))

    print("\nCódigos de Huffman:")
    for simbolo, codigo in codigo_huffman:
        print(f"{simbolo}: {codigo}")

    # Paso 6: Dibujar árbol usando networkx
    try:
        import networkx as nx

        G = nx.Graph()

        for simbolo, codigo in codigo_huffman:
            nodo = ""
            for bit in codigo:
                anterior = nodo
                nodo += bit
                G.add_edge(anterior, nodo)
            G.nodes[nodo]["label"] = simbolo

        pos = nx.spring_layout(G)
        etiquetas = {n: G.nodes[n].get("label", n) for n in G.nodes}
        nx.draw(G, pos, with_labels=True, labels=etiquetas,
                node_size=1000, node_color="skyblue", font_size=9)

        plt.title("Árbol de Huffman")
        plt.savefig("docs/evidencias/huffman_tree.png")
        plt.close()

    except ImportError:
        print("networkx no está instalado, no se pudo generar huffman_tree.png")
