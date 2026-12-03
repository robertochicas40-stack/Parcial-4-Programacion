from collections import deque
import heapq
import math
import time
import unittest


class NodoAVL:
    def __init__(self, codigo, destino=None, prioridad=None):
        self.codigo = codigo
        self.destino = destino
        self.prioridad = prioridad
        self.izq = None
        self.der = None
        self.altura = 0


class ArbolAVL:
    def __init__(self):
        self.raiz = None
        self.rotaciones = []

    def altura_nodo(self, nodo):
        return -1 if nodo is None else nodo.altura

    def actualizar_altura(self, nodo):
        if nodo is not None:
            nodo.altura = 1 + max(self.altura_nodo(nodo.izq), self.altura_nodo(nodo.der))

    def factor_equilibrio(self, nodo):
        if nodo is None:
            return 0
        return self.altura_nodo(nodo.izq) - self.altura_nodo(nodo.der)

    def rotacion_derecha(self, z):
        y = z.izq
        t3 = y.der
        y.der = z
        z.izq = t3
        self.actualizar_altura(z)
        self.actualizar_altura(y)
        return y

    def rotacion_izquierda(self, z):
        y = z.der
        t2 = y.izq
        y.izq = z
        z.der = t2
        self.actualizar_altura(z)
        self.actualizar_altura(y)
        return y

    def rotacion_izquierda_derecha(self, z):
        z.izq = self.rotacion_izquierda(z.izq)
        return self.rotacion_derecha(z)

    def rotacion_derecha_izquierda(self, z):
        z.der = self.rotacion_derecha(z.der)
        return self.rotacion_izquierda(z)

    def _balancear(self, nodo, evento=""):
        self.actualizar_altura(nodo)
        fe = self.factor_equilibrio(nodo)

        if fe > 1:
            if self.factor_equilibrio(nodo.izq) >= 0:
                self.rotaciones.append((evento, nodo.codigo, fe, "Simple derecha (LL)"))
                return self.rotacion_derecha(nodo)
            self.rotaciones.append((evento, nodo.codigo, fe, "Doble izq-der (LR)"))
            return self.rotacion_izquierda_derecha(nodo)

        if fe < -1:
            if self.factor_equilibrio(nodo.der) <= 0:
                self.rotaciones.append((evento, nodo.codigo, fe, "Simple izquierda (RR)"))
                return self.rotacion_izquierda(nodo)
            self.rotaciones.append((evento, nodo.codigo, fe, "Doble der-izq (RL)"))
            return self.rotacion_derecha_izquierda(nodo)

        return nodo

    def insertar(self, codigo, destino=None, prioridad=None):
        self.raiz = self._insertar_rec(self.raiz, codigo, destino, prioridad)

    def _insertar_rec(self, nodo, codigo, destino, prioridad):
        if nodo is None:
            return NodoAVL(codigo, destino, prioridad)
        if codigo < nodo.codigo:
            nodo.izq = self._insertar_rec(nodo.izq, codigo, destino, prioridad)
        elif codigo > nodo.codigo:
            nodo.der = self._insertar_rec(nodo.der, codigo, destino, prioridad)
        else:
            nodo.destino = destino
            nodo.prioridad = prioridad
            return nodo
        return self._balancear(nodo, f"Insertar {codigo}")

    def _minimo(self, nodo):
        actual = nodo
        while actual.izq is not None:
            actual = actual.izq
        return actual

    def eliminar(self, codigo):
        self.raiz = self._eliminar_rec(self.raiz, codigo)

    def _eliminar_rec(self, nodo, codigo):
        if nodo is None:
            return None
        if codigo < nodo.codigo:
            nodo.izq = self._eliminar_rec(nodo.izq, codigo)
        elif codigo > nodo.codigo:
            nodo.der = self._eliminar_rec(nodo.der, codigo)
        else:
            if nodo.izq is None:
                return nodo.der
            if nodo.der is None:
                return nodo.izq
            sucesor = self._minimo(nodo.der)
            nodo.codigo = sucesor.codigo
            nodo.destino = sucesor.destino
            nodo.prioridad = sucesor.prioridad
            nodo.der = self._eliminar_rec(nodo.der, sucesor.codigo)
        return self._balancear(nodo, f"Eliminar {codigo}")

    def buscar(self, codigo):
        actual = self.raiz
        comparaciones = 0
        while actual is not None:
            comparaciones += 1
            if codigo == actual.codigo:
                return actual, comparaciones
            actual = actual.izq if codigo < actual.codigo else actual.der
        return None, comparaciones

    def preorden(self, nodo=None, inicio=True):
        nodo = self.raiz if inicio else nodo
        if nodo is None:
            return []
        return [nodo.codigo] + self.preorden(nodo.izq, False) + self.preorden(nodo.der, False)

    def inorden(self, nodo=None, inicio=True):
        nodo = self.raiz if inicio else nodo
        if nodo is None:
            return []
        return self.inorden(nodo.izq, False) + [nodo.codigo] + self.inorden(nodo.der, False)

    def postorden(self, nodo=None, inicio=True):
        nodo = self.raiz if inicio else nodo
        if nodo is None:
            return []
        return self.postorden(nodo.izq, False) + self.postorden(nodo.der, False) + [nodo.codigo]

    def por_niveles(self):
        if self.raiz is None:
            return []
        salida = []
        cola = deque([self.raiz])
        while cola:
            actual = cola.popleft()
            salida.append((actual.codigo, self.factor_equilibrio(actual)))
            if actual.izq:
                cola.append(actual.izq)
            if actual.der:
                cola.append(actual.der)
        return salida

    def altura(self):
        return self.altura_nodo(self.raiz)

    def contar_hojas(self, nodo=None, inicio=True):
        nodo = self.raiz if inicio else nodo
        if nodo is None:
            return 0
        if nodo.izq is None and nodo.der is None:
            return 1
        return self.contar_hojas(nodo.izq, False) + self.contar_hojas(nodo.der, False)


class BSTSimple:
    class Nodo:
        def __init__(self, codigo):
            self.codigo = codigo
            self.izq = None
            self.der = None

    def __init__(self):
        self.raiz = None

    def insertar(self, codigo):
        if self.raiz is None:
            self.raiz = self.Nodo(codigo)
            return
        actual = self.raiz
        while True:
            if codigo < actual.codigo:
                if actual.izq is None:
                    actual.izq = self.Nodo(codigo)
                    return
                actual = actual.izq
            elif codigo > actual.codigo:
                if actual.der is None:
                    actual.der = self.Nodo(codigo)
                    return
                actual = actual.der
            else:
                return

    def altura(self):
        if self.raiz is None:
            return -1
        h = -1
        cola = deque([self.raiz])
        while cola:
            h += 1
            for _ in range(len(cola)):
                n = cola.popleft()
                if n.izq:
                    cola.append(n.izq)
                if n.der:
                    cola.append(n.der)
        return h

    def buscar(self, codigo):
        actual = self.raiz
        comp = 0
        while actual is not None:
            comp += 1
            if codigo == actual.codigo:
                return actual, comp
            actual = actual.izq if codigo < actual.codigo else actual.der
        return None, comp


class UnionFind:
    def __init__(self, elementos):
        self.padre = {e: e for e in elementos}
        self.rango = {e: 0 for e in elementos}

    def find(self, x):
        if self.padre[x] != x:
            self.padre[x] = self.find(self.padre[x])
        return self.padre[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rango[rx] < self.rango[ry]:
            self.padre[rx] = ry
        elif self.rango[rx] > self.rango[ry]:
            self.padre[ry] = rx
        else:
            self.padre[ry] = rx
            self.rango[rx] += 1
        return True


class GrafoLogistico:
    def __init__(self):
        self.ady = {}
        self.aristas_dobles = []

    def agregar_vertice(self, v):
        if v not in self.ady:
            self.ady[v] = {}

    def agregar_ruta(self, u, v, tiempo, costo, doble_sentido=True):
        self.agregar_vertice(u)
        self.agregar_vertice(v)
        self.ady[u][v] = {"tiempo": tiempo, "costo": costo}
        if doble_sentido:
            self.ady[v][u] = {"tiempo": tiempo, "costo": costo}
            self.aristas_dobles.append((u, v, tiempo, costo))

    def matriz_tiempos(self):
        vertices = sorted(self.ady.keys())
        matriz = [
            [self.ady[u][v]["tiempo"] if v in self.ady[u] else 0 for v in vertices]
            for u in vertices
        ]
        return vertices, matriz

    def bfs(self, inicio):
        if inicio not in self.ady:
            return []
        visitados = [inicio]
        cola = deque([inicio])
        while cola:
            actual = cola.popleft()
            for vecino in sorted(self.ady[actual].keys()):
                if vecino not in visitados:
                    visitados.append(vecino)
                    cola.append(vecino)
        return visitados

    def dfs_recursivo(self, actual, visitados=None):
        if visitados is None:
            visitados = []
        if actual not in self.ady:
            return visitados
        if actual not in visitados:
            visitados.append(actual)
            for vecino in sorted(self.ady[actual].keys()):
                self.dfs_recursivo(vecino, visitados)
        return visitados

    def dfs_iterativo(self, inicio):
        if inicio not in self.ady:
            return []
        visitados = []
        pila = [inicio]
        while pila:
            actual = pila.pop()
            if actual not in visitados:
                visitados.append(actual)
                for vecino in sorted(self.ady[actual].keys(), reverse=True):
                    if vecino not in visitados:
                        pila.append(vecino)
        return visitados

    def dijkstra(self, origen, criterio="tiempo"):
        if origen not in self.ady:
            raise ValueError(f"Centro '{origen}' inexistente.")
        if criterio not in ("tiempo", "costo"):
            raise ValueError("Criterio debe ser 'tiempo' o 'costo'.")

        dist = {v: float("inf") for v in self.ady}
        pred = {v: None for v in self.ady}
        dist[origen] = 0
        heap = [(0, origen)]

        while heap:
            d_actual, u = heapq.heappop(heap)
            if d_actual > dist[u]:
                continue
            for v, pesos in self.ady[u].items():
                nueva_d = d_actual + pesos[criterio]
                if nueva_d < dist[v]:
                    dist[v] = nueva_d
                    pred[v] = u
                    heapq.heappush(heap, (nueva_d, v))

        return dist, pred

    def reconstruir_camino(self, pred, origen, destino):
        camino = []
        actual = destino
        while actual is not None:
            camino.append(actual)
            if actual == origen:
                break
            actual = pred[actual]
        camino.reverse()
        return camino if camino and camino[0] == origen else []

    def mejor_ruta(self, origen, destino, criterio="tiempo"):
        dist, pred = self.dijkstra(origen, criterio)
        if dist[destino] == float("inf"):
            return float("inf"), []
        return dist[destino], self.reconstruir_camino(pred, origen, destino)

    def ruta_con_parada(self, origen, parada, destino, criterio="tiempo"):
        d1, c1 = self.mejor_ruta(origen, parada, criterio)
        d2, c2 = self.mejor_ruta(parada, destino, criterio)
        if d1 == float("inf") or d2 == float("inf"):
            return float("inf"), []
        return d1 + d2, c1 + c2[1:]

    def cerrar_ruta(self, u, v, bidireccional=True):
        guardadas = {}
        if u in self.ady and v in self.ady[u]:
            guardadas[(u, v)] = self.ady[u].pop(v)
        if bidireccional and v in self.ady and u in self.ady[v]:
            guardadas[(v, u)] = self.ady[v].pop(u)
        return guardadas

    def restaurar_ruta(self, guardadas):
        for (u, v), pesos in guardadas.items():
            self.ady[u][v] = pesos

    def verificar_conectividad_desde(self, origen="A"):
        alcanzables = set(self.bfs(origen))
        inalcanzables = sorted(list(set(self.ady.keys()) - alcanzables))
        return len(inalcanzables) == 0, inalcanzables

    def kruskal_mst(self, criterio="tiempo"):
        idx = 2 if criterio == "tiempo" else 3
        ordenadas = sorted(self.aristas_dobles, key=lambda x: x[idx])
        uf = UnionFind(self.ady.keys())
        mst = []
        total = 0
        for u, v, t, c in ordenadas:
            if uf.union(u, v):
                peso = t if criterio == "tiempo" else c
                mst.append((u, v, peso))
                total += peso
        return mst, total


class SistemaDespacho:
    def __init__(self):
        self.inventario = ArbolAVL()
        self.red = GrafoLogistico()

    def cargar_datos(self):
        metadatos = {
            35: ("F", "tiempo"),
            65: ("H", "costo"),
            45: ("G", "tiempo"),
            90: ("H", "tiempo"),
            100: ("G", "costo"),
            20: ("E", "costo"),
            110: ("D", "tiempo"),
        }
        iniciales = [50, 30, 70, 20, 40, 60, 80, 35, 45, 65]
        lote_ordenado = [85, 90, 95, 100, 110]

        for cod in iniciales + lote_ordenado:
            dest, prio = metadatos.get(cod, ("A", "tiempo"))
            self.inventario.insertar(cod, dest, prio)

        rutas_dobles = [
            ("A", "B", 4, 6), ("A", "C", 2, 5), ("B", "C", 1, 2), ("B", "D", 5, 9),
            ("C", "D", 8, 7), ("C", "E", 10, 15), ("D", "E", 2, 3), ("D", "F", 6, 8),
            ("E", "F", 3, 4), ("E", "G", 7, 10), ("F", "G", 4, 6),
        ]
        for u, v, t, c in rutas_dobles:
            self.red.agregar_ruta(u, v, t, c, doble_sentido=True)

        rutas_un_sentido = [
            ("G", "H", 2, 3),
            ("H", "D", 3, 4),
            ("H", "A", 12, 14),
        ]
        for u, v, t, c in rutas_un_sentido:
            self.red.agregar_ruta(u, v, t, c, doble_sentido=False)

    def despachar(self, codigo, origen="A"):
        if not isinstance(codigo, int) or isinstance(codigo, bool) or codigo <= 0:
            return {"ok": False, "error": f"Código inválido: {codigo}"}
        if origen not in self.red.ady:
            return {"ok": False, "error": f"Centro de origen inexistente: {origen}"}

        nodo, comparaciones = self.inventario.buscar(codigo)
        if nodo is None:
            return {
                "ok": False,
                "error": f"Paquete {codigo} no existe en inventario (comparaciones: {comparaciones})."
            }

        total, camino = self.red.mejor_ruta(origen, nodo.destino, nodo.prioridad)
        if total == float("inf"):
            return {
                "ok": False,
                "error": f"Destino {nodo.destino} inalcanzable desde {origen}."
            }

        unidad = "min" if nodo.prioridad == "tiempo" else "USD"
        return {
            "ok": True,
            "codigo": codigo,
            "destino": nodo.destino,
            "prioridad": nodo.prioridad,
            "comparaciones": comparaciones,
            "camino": " -> ".join(camino),
            "total": f"{total} {unidad}",
        }


class TestRedLogistica(unittest.TestCase):
    def setUp(self):
        self.sistema = SistemaDespacho()
        self.sistema.cargar_datos()

    def test_01_rotacion_rr(self):
        avl = ArbolAVL()
        for x in [10, 20, 30]:
            avl.insertar(x)
        self.assertEqual(avl.raiz.codigo, 20)

    def test_02_rotacion_ll(self):
        avl = ArbolAVL()
        for x in [30, 20, 10]:
            avl.insertar(x)
        self.assertEqual(avl.raiz.codigo, 20)

    def test_03_rotacion_lr(self):
        avl = ArbolAVL()
        for x in [30, 10, 20]:
            avl.insertar(x)
        self.assertEqual(avl.raiz.codigo, 20)

    def test_04_rotacion_rl(self):
        avl = ArbolAVL()
        for x in [10, 30, 20]:
            avl.insertar(x)
        self.assertEqual(avl.raiz.codigo, 20)

    def test_05_eliminar_dos_hijos(self):
        avl = ArbolAVL()
        for x in [50, 30, 70, 20, 40, 60, 80, 35, 45, 65]:
            avl.insertar(x)
        avl.eliminar(30)
        self.assertEqual(avl.raiz.izq.codigo, 35)
        self.assertEqual(avl.inorden(), [20, 35, 40, 45, 50, 60, 65, 70, 80])

    def test_06_codigo_inexistente(self):
        nodo, comp = self.sistema.inventario.buscar(999)
        self.assertIsNone(nodo)
        self.assertGreater(comp, 0)

    def test_07_dijkstra_tiempo(self):
        dist, cam = self.sistema.red.mejor_ruta("A", "H", "tiempo")
        self.assertEqual(dist, 19)
        self.assertEqual(cam, ["A", "C", "B", "D", "E", "G", "H"])

    def test_08_dijkstra_costo(self):
        dist, cam = self.sistema.red.mejor_ruta("A", "H", "costo")
        self.assertEqual(dist, 28)
        self.assertEqual(cam, ["A", "C", "D", "E", "G", "H"])

    def test_09_parada_obligatoria(self):
        dist, cam = self.sistema.red.ruta_con_parada("A", "F", "H", "tiempo")
        self.assertEqual(dist, 19)
        self.assertIn("F", cam)

    def test_10_cierre_y_conectividad(self):
        respaldo = self.sistema.red.cerrar_ruta("C", "D")
        conexo, inalc = self.sistema.red.verificar_conectividad_desde("A")
        self.assertTrue(conexo)
        self.assertEqual(inalc, [])
        self.sistema.red.restaurar_ruta(respaldo)

    def test_11_kruskal(self):
        mst, total = self.sistema.red.kruskal_mst("tiempo")
        self.assertEqual(len(mst), 6)
        self.assertEqual(total, 17)

    def test_12_despacho_y_errores(self):
        self.assertTrue(self.sistema.despachar(35, "A")["ok"])
        self.assertFalse(self.sistema.despachar(999, "A")["ok"])


def ejecutar_reporte():
    avl = ArbolAVL()
    for c in [50, 30, 70, 20, 40, 60, 80, 35, 45, 65]:
        avl.insertar(c)

    print("A2 Niveles (nodo, FE):", avl.por_niveles())
    print("A2 Altura:", avl.altura(), "| Hojas:", avl.contar_hojas())
    print("A2 Preorden:", avl.preorden())
    print("A2 Inorden:", avl.inorden())
    print("A2 Postorden:", avl.postorden())

    for c in [85, 90, 95, 100, 110]:
        avl.insertar(c)
    print("A3 Rotaciones:", avl.rotaciones)
    print("A3 Niveles final:", avl.por_niveles())

    avl.eliminar(30)
    print("A4 Tras eliminar 30:", avl.por_niveles())
    avl.eliminar(70)
    print("A4 Tras eliminar 70:", avl.por_niveles())

    for n in [1000, 5000]:
        bst = BSTSimple()
        avl_exp = ArbolAVL()
        t0 = time.perf_counter()
        for i in range(1, n + 1):
            bst.insertar(i)
        t_bst = (time.perf_counter() - t0) * 1000

        t1 = time.perf_counter()
        for i in range(1, n + 1):
            avl_exp.insertar(i)
        t_avl = (time.perf_counter() - t1) * 1000

        _, cb = bst.buscar(n)
        _, ca = avl_exp.buscar(n)
        print(
            f"A5 n={n} log2={math.log2(n):.2f} | "
            f"BST alt={bst.altura()} comp={cb} ({t_bst:.2f}ms) | "
            f"AVL alt={avl_exp.altura()} comp={ca} ({t_avl:.2f}ms)"
        )

    sistema = SistemaDespacho()
    sistema.cargar_datos()
    red = sistema.red

    vertices, matriz = red.matriz_tiempos()
    print("B1 Matriz tiempos:", vertices)
    for v, fila in zip(vertices, matriz):
        print(f"  {v}: {fila}")

    print("B2 BFS D:", red.bfs("D"))
    print("B2 DFS rec D:", red.dfs_recursivo("D"))
    print("B2 DFS iter D:", red.dfs_iterativo("D"))

    for dest in vertices:
        dt, ct = red.mejor_ruta("A", dest, "tiempo")
        dc, cc = red.mejor_ruta("A", dest, "costo")
        print(f"B3 A->{dest}: tiempo={dt} ({'->'.join(ct)}) | costo=${dc} ({'->'.join(cc)})")

    dt_sin, ct_sin = red.mejor_ruta("A", "H", "tiempo")
    dt_par, ct_par = red.ruta_con_parada("A", "F", "H", "tiempo")
    print(f"B4 Sin parada: {dt_sin} ({'->'.join(ct_sin)}) | Con parada F: {dt_par} ({'->'.join(ct_par)})")

    respaldo = red.cerrar_ruta("C", "D")
    dt_af, ct_af = red.mejor_ruta("A", "F", "tiempo")
    print(f"B5 C-D cerrada -> A->F: {dt_af} ({'->'.join(ct_af)})")
    red.restaurar_ruta(respaldo)

    criticas = []
    for u, v, _, _ in list(red.aristas_dobles):
        resp = red.cerrar_ruta(u, v)
        conexo, inalc = red.verificar_conectividad_desde("A")
        if not conexo:
            criticas.append((u, v, inalc))
        red.restaurar_ruta(resp)
    print("B5 Rutas críticas:", criticas if criticas else "Ninguna")

    mst, total_mst = red.kruskal_mst("tiempo")
    print("B6 Kruskal MST:", mst, "Total:", total_mst)

    for cod in [35, 65, 45, 90, 100, 20, 110, 999]:
        print("C3:", sistema.despachar(cod, "A"))

    sistema.inventario.eliminar(35)
    print("C3 Tras eliminar 35:", sistema.despachar(35, "A"))

    sistema_cd = SistemaDespacho()
    sistema_cd.cargar_datos()
    sistema_cd.red.cerrar_ruta("C", "D")
    for cod in [35, 65, 45, 90, 100, 20, 110]:
        print("C4 (C-D cerrada):", sistema_cd.despachar(cod, "A"))

    unittest.main(argv=["first-arg-is-ignored"], exit=False, verbosity=2)


if __name__ == "__main__":
    ejecutar_reporte()