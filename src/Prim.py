"""
Este codigo contiene el algoritmo de Prim que sirve para encontrar un Árbol de Expansión Mínima 
a partir de un grafo con pesos. El grafo se carga desde un archivo y se dibuja una imagen 
del resultado en PNG.
"""

import heapq
import networkx as nx
import matplotlib.pyplot as plt
import os

def EjecutarPrim(Grafo):
    """
    Esta función aplica el algoritmo de Prim para obtener el Árbol de Expansión Mínima (MST).
    Lo que hace es recorrer el grafo empezando desde cualquier nodo, eligiendo siempre 
    las conexiones de menor peso para unir todos los nodos sin formar ciclos.

    Parámetro:
    - Grafo (dict): El grafo representado con un diccionario, donde cada nodo tiene sus vecinos y pesos.

    Resultado:
    - Muestra en consola las conexiones del árbol mínimo.
    - Genera una imagen llamada 'prim_mst.png' y la guarda en la carpeta docs/evidencias/.
    """
    visitado = set()
    arbol_expansion = []
    inicio = next(iter(Grafo))  # Comienza desde cualquier nodo
    cola = [(0, inicio, None)]  # (peso, nodo_actual, nodo_padre)

    while cola:
        peso, nodo, padre = heapq.heappop(cola)
        if nodo in visitado:
            continue
        visitado.add(nodo)
        if padre:
            arbol_expansion.append((padre, nodo, peso))
        for vecino, p in Grafo[nodo]:
            if vecino not in visitado:
                heapq.heappush(cola, (p, vecino, nodo))

    print("\nÁrbol de Expansión Mínima (Prim):")
    for arista in arbol_expansion:
        print(arista)

    # Dibuja el resultado en imagen PNG
    G = nx.Graph()
    G.add_weighted_edges_from(arbol_expansion)
    pos = nx.spring_layout(G)
    plt.figure()
    nx.draw(G, pos, with_labels=True, node_color='lightblue', edge_color='gray')
    nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): d for u, v, d in arbol_expansion})
    os.makedirs("docs/evidencias", exist_ok=True)
    plt.title("Árbol MST - Prim")
    plt.savefig("docs/evidencias/prim_mst.png")
    plt.close()
