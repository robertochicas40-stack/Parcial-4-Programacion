# Red Logística Inteligente — Parcial Unidad 4

Proyecto integrador de la asignatura **Aplicación de Modelos de Programación y Estructura de Datos** (Unidad 4: Estructuras de datos no lineales), Universidad Francisco Gavidia.

El sistema combina un **Árbol AVL autobalanceado** para gestionar el inventario dinámico de paquetes y un **Grafo dirigido ponderado** (tiempo en minutos y costo en USD) para calcular rutas óptimas de despacho, simular cierres viales y obtener el árbol de expansión mínima.

---

## Características principales

* **Inventario en Árbol AVL (`ArbolAVL`):** inserción, búsqueda con conteo de comparaciones, eliminación de nodos con dos hijos mediante sucesor inorden, recorridos (preorden, inorden, postorden y por niveles), cálculo de altura, conteo de hojas y rebalanceo automático mediante rotaciones simples (`LL`, `RR`) y dobles (`LR`, `RL`).
* **Red Logística Dirigida (`GrafoLogistico`):** modelado con listas de adyacencia dirigidas y doble peso (`tiempo` y `costo`), generación de matriz de adyacencia de tiempos, recorridos `BFS` y `DFS` (recursivo e iterativo con pila).
* **Optimización de Rutas y Conectividad:**
  * **Dijkstra con cola de prioridad (`heapq`):** cálculo de ruta mínima por criterio seleccionable (`tiempo` o `costo`).
  * **Parada obligatoria:** encadenamiento de rutas (`origen → parada → destino`).
  * **Simulación de cierres:** desactivación/restauración de rutas y detección de puentes críticos mediante `BFS`.
  * **Árbol de Expansión Mínima (MST):** algoritmo de **Kruskal** implementado con estructura **Union-Find** (compresión de caminos y unión por rango).
* **Sistema Integrado de Despacho (`SistemaDespacho`):** localización del paquete en el AVL, cálculo automático de ruta según su prioridad y manejo controlado de errores (códigos inexistentes, destinos inalcanzables tras cierres y entradas inválidas).

---

## Estructura del repositorio

```text
├── CodigoP4.py          # Implementación completa (AVL, Grafo, Despacho, reporte y pruebas)
└── README.md        # Documentación e instrucciones de ejecución
