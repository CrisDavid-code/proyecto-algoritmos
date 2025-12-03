# Proyecto Final – Análisis de Algoritmos

**Universidad Da Vinci**  
**Curso:** Análisis de Algoritmos  
**Proyecto:** Implementación de Algoritmos Clásicos  
**Nombre:** Cristian David Aguilar  
**Carné:** 202301199  
**Fecha:** 02/12/2025

---

## Objetivo General

Desarrollar un sistema integral que implemente, analice y visualice los algoritmos clásicos: Prim, Kruskal, Dijkstra y Huffman, utilizando archivos externos para entrada de datos, generando imágenes como evidencia, aplicando un flujo profesional con Gitflow.

---

## Objetivos Específicos

- Implementar de forma modular los algoritmos:
  - Prim (Árbol de Expansión Mínima)
  - Kruskal (Árbol de Expansión Mínima)
  - Dijkstra (Rutas más cortas)
  - Huffman (Codificación óptima)
- Leer grafos desde archivos CSV y textos desde archivos .txt
- Generar gráficos PNG como salida visual obligatoria
- Documentar el proyecto utilizando un README.md profesional
- Aplicar Gitflow con ramas, PRs, merges, tags
- Explicar la complejidad teórica de cada algoritmo

---

## Fundamentos Teóricos y Complejidad

### Prim
Construye el Árbol de Expansión Mínima (MST) seleccionando aristas de menor peso desde un nodo inicial.  
**Complejidad:** `O(E log V)`

### Kruskal
Construye el MST uniendo componentes con aristas mínimas, evitando ciclos.  
**Complejidad:** `O(E log E)`

### Dijkstra
Calcula distancias mínimas desde un nodo origen a todos los demás.  
**Complejidad:** `O((V + E) log V)`

### Huffman
Construye un árbol binario óptimo para compresión de texto, basado en frecuencia.  
**Complejidad:** `O(n log n)`

---

## Formato de Entrada

### CSV (`data/grafo.csv`)
```
Origen,Destino,Peso
A,B,2
A,C,3
B,C,1
B,D,1
C,D,4
```

### TXT (`data/texto.txt`)
```
Este es un ejemplo de texto para aplicar el algoritmo de Huffman
```

---

## Ejecución del Programa

Ejecutar el archivo `main.py`. Se mostrará el siguiente menú interactivo:

```
--- Proyecto Final: Análisis de Algoritmos ---
1. Algoritmo de Prim
2. Algoritmo de Kruskal
3. Algoritmo de Dijkstra
4. Árbol de Huffman
5. Salir
```

---

## Resultados en PNG

| Algoritmo            | Imagen PNG generada                              |
|----------------------|--------------------------------------------------|
| Prim                 | ![Prim](docs/evidencias/prim_mst.png)             |
| Kruskal              | ![Kruskal](docs/evidencias/kruskal_mst.png)       |
| Dijkstra             | ![Dijkstra](docs/evidencias/dijkstra_paths.png)   |
| Huffman – Árbol      | ![Huffman Tree](docs/evidencias/huffman_tree.png) |
| Huffman – Frecuencias| ![Huffman Freq](docs/evidencias/huffman_freq.png) |

---

## Gitflow Aplicado

- `main`
- `develop`
- `feature/prim`
- `feature/kruskal`
- `feature/dijkstra`
- `feature/huffman`
- `hotfix/cambiar_nombre_readme`
- `release/v1.0.0`
- **Tag aplicado:** `v1.0.0`

#### Capturas almacenadas en `docs/evidencias/`:

- `git branch -a`
- `git log --oneline --graph`
- PR de `feature → develop`
- PR de `develop → main`
- Ejecución de menú

---

## Conclusiones

Este proyecto permitió aplicar de forma práctica los algoritmos fundamentales de grafos y compresión, poniendo en practica el desarrollo modular, la lectura de archivos externos y la visualización de resultados. Además, se aplicó el flujo Gitflow para una gestión profesional del código fuente. Fue posible tener más conocimientos de algoritmos, visualización y trabajo colaborativo con control de versiones.

---

**Cristian David Aguilar**  
Universidad Da Vinci
