"""
En este codigo contiene la implementación del algoritmo de Kruskal para obtener el Árbol 
de Expansión Mínima (MST) de un grafo no dirigido y ponderado. A diferencia de Prim, 
Kruskal trabaja ordenando todas las aristas por peso e incluye las que no formen ciclos.
"""

import networkx as nx
import matplotlib.pyplot as plt
import os

def EjecutarKruskal(Grafo):
    """
    Esta función aplica el algoritmo de Kruskal para encontrar el Árbol de Expansión Mínima.
    Se ordenan todas las aristas del grafo por peso y se agregan las que no generen ciclos 
    utilizando conjuntos disjuntos.

    Parámetro:
    - Grafo (dict): Grafo no dirigido representado con un diccionario de listas.

    Resultado:
    - Imprime en consola el árbol de expansión mínima.
    - Genera la imagen 'kruskal_mst.png' en docs/evidencias/.
    """
    aristas = []
    for nodo in Grafo:
        for vecino, peso in Grafo[nodo]:
            if (vecino, nodo, peso) not in aristas:
                aristas.append((nodo, vecino, peso))
    aristas.sort(key=lambda x: x[2])

    padre = {}
    def Encontrar(n):
        while padre[n] != n:
            padre[n] = padre[padre[n]]
            n = padre[n]
        return n

    def Union(x, y):
        padre[Encontrar(x)] = Encontrar(y)

    for nodo in Grafo:
        padre[nodo] = nodo

    mst = []
    for u, v, peso in aristas:
        if Encontrar(u) != Encontrar(v):
            Union(u, v)
            mst.append((u, v, peso))

    print("\nÁrbol de Expansión Mínima (Kruskal):")
    for arista in mst:
        print(arista)

    # Dibuja el grafo resultante y guarda la imagen
    G = nx.Graph()
    G.add_weighted_edges_from(mst)
    pos = nx.spring_layout(G)
    plt.figure()
    nx.draw(G, pos, with_labels=True, node_color='lightgreen', edge_color='black')
    nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): d for u, v, d in mst})
    os.makedirs("docs/evidencias", exist_ok=True)
    plt.title("Árbol MST - Kruskal")
    plt.savefig("docs/evidencias/kruskal_mst.png")
    plt.close()
