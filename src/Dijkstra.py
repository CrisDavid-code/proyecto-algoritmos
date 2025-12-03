"""
En este codigo se implementa el algoritmo de Dijkstra para encontrar las rutas más cortas
desde un nodo origen hacia todos los demás nodos en un grafo ponderado.
También genera una imagen en PNG resaltando las rutas mínimas.
"""

import heapq
import networkx as nx
import matplotlib.pyplot as plt
import os

def EjecutarDijkstra(Grafo, NodoInicio):
    """
    Ejecuta el algoritmo de Dijkstra sobre un grafo dado, mostrando en consola
    las distancias mínimas desde el nodo de inicio hacia todos los demás nodos,
    y genera una imagen con los caminos resaltados.

    Parámetros:
    - Grafo (dict): Diccionario donde cada nodo apunta a una lista de tuplas (vecino, peso).
    - NodoInicio (str): Nodo desde donde se calcularán las rutas más cortas.

    Salida:
    - Imprime distancias en consola.
    - Genera la imagen 'dijkstra_paths.png' en docs/evidencias/ 
    """
    distancias = {nodo: float('inf') for nodo in Grafo}
    distancias[NodoInicio] = 0
    cola = [(0, NodoInicio)]
    predecesores = {}

    while cola:
        distancia_actual, nodo_actual = heapq.heappop(cola)
        if distancia_actual > distancias[nodo_actual]:
            continue
        for vecino, peso in Grafo[nodo_actual]:
            nueva_dist = distancia_actual + peso
            if nueva_dist < distancias[vecino]:
                distancias[vecino] = nueva_dist
                predecesores[vecino] = nodo_actual
                heapq.heappush(cola, (nueva_dist, vecino))

    print(f"\nDistancias desde {NodoInicio} (Dijkstra):")
    for nodo in distancias:
        print(f"{nodo}: {distancias[nodo]}")

    # Reconstrucción de rutas
    caminos = []
    for nodo in Grafo:
        if nodo == NodoInicio or nodo not in predecesores:
            continue
        actual = nodo
        while actual != NodoInicio:
            anterior = predecesores[actual]
            caminos.append((anterior, actual))
            actual = anterior

    # Crear grafo con NetworkX
    G = nx.DiGraph()
    for nodo in Grafo:
        for vecino, peso in Grafo[nodo]:
            G.add_edge(nodo, vecino, weight=peso)

    pos = nx.spring_layout(G)
    plt.figure()
    nx.draw(G, pos, with_labels=True, node_color='lightyellow')
    nx.draw_networkx_edge_labels(G, pos, edge_labels={(u, v): d['weight'] for u, v, d in G.edges(data=True)})
    nx.draw_networkx_edges(G, pos, edgelist=caminos, edge_color='red', width=2)
    os.makedirs("docs/evidencias", exist_ok=True)
    plt.title(f"Rutas mínimas desde {NodoInicio} - Dijkstra")
    plt.savefig("docs/evidencias/dijkstra_paths.png")
    plt.close()
