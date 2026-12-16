"""
Лабораторная работа №4. Задание 2. Признак Хватала (Хватала — Эрдёша).

Теорема: если вершинная связность графа не меньше его числа независимости,
    kappa(G) >= alpha(G)   (и n >= 3),
то граф G гамильтонов. Это ДОСТАТОЧНОЕ условие:
при kappa < alpha признак ответа не даёт.

Ввод:   характеристическое число alpha(G) и вершинная связность kappa(G)
Вывод:  наличие цикла Гамильтона + визуализация графа G
"""
from math import factorial

import networkx as nx
import matplotlib.pyplot as plt


def chvatal_criterion(alpha: int, kappa: int) -> bool:
    """True, если признак гарантирует наличие гамильтонова цикла."""
    return kappa >= alpha


def build_graph(alpha: int, kappa: int) -> nx.Graph:
    """
    Строит пример графа с заданными alpha и kappa (для визуализации):
    полный граф K_kappa, соединённый со всеми вершинами alpha непересекающихся
    рёбер (клик K_2). Независимое множество: по одной вершине из каждой клики
    -> alpha(G) = alpha; чтобы разбить граф, нужно удалить все kappa вершин
    ядра -> kappa(G) = kappa.
    """
    if alpha == 1:                       # alpha = 1 -> полный граф K_{kappa+1}
        return nx.complete_graph(kappa + 1)
    G = nx.Graph()
    core = [f"c{i}" for i in range(kappa)]
    G.add_nodes_from(core)
    G.add_edges_from((u, v) for i, u in enumerate(core) for v in core[i + 1:])
    for j in range(alpha):
        a, b = f"a{j}", f"b{j}"
        G.add_edge(a, b)
        for c in core:
            G.add_edges_from([(a, c), (b, c)])
    return G


def alpha_kappa(G: nx.Graph):
    """Вычисляет alpha(G) и kappa(G) по самому графу."""
    alpha = max(len(c) for c in nx.find_cliques(nx.complement(G)))
    kappa = nx.node_connectivity(G)
    return alpha, kappa


def find_hamilton_cycle(G: nx.Graph):
    """Перебор с возвратом (для небольших графов, n <= ~15)."""
    nodes = list(G.nodes)
    n = len(nodes)
    if n < 3:
        return None
    start = nodes[0]
    path = [start]

    def dfs():
        if len(path) == n:
            return G.has_edge(path[-1], start)
        for v in G[path[-1]]:
            if v not in path:
                path.append(v)
                if dfs():
                    return True
                path.pop()
        return False

    return path + [start] if dfs() else None


def draw(G: nx.Graph, cycle, title: str, pos=None):
    if pos is None:
        pos = nx.spring_layout(G, seed=3)
    plt.figure(figsize=(6, 6))
    nx.draw_networkx(G, pos, node_color="#9ecae1", edge_color="#888888",
                     node_size=500, font_size=8)
    if cycle:
        edges = list(zip(cycle, cycle[1:]))
        nx.draw_networkx_edges(G, pos, edgelist=edges, edge_color="red", width=2.5)
    plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def report(alpha: int, kappa: int, G: nx.Graph, pos=None, name: str = "G"):
    print(f"alpha({name}) = {alpha}, kappa({name}) = {kappa}")
    if chvatal_criterion(alpha, kappa):
        print(f"Признак Хватала ВЫПОЛНЯЕТСЯ: kappa >= alpha ({kappa} >= {alpha})")
        print("Вывод: цикл Гамильтона СУЩЕСТВУЕТ")
    else:
        print(f"Признак Хватала НЕ ВЫПОЛНЯЕТСЯ: kappa < alpha ({kappa} < {alpha})")
        print("Вывод: признак ответа не даёт (цикл может как существовать, так и нет)")
    cycle = find_hamilton_cycle(G) if G.number_of_nodes() <= 15 else None
    if G.number_of_nodes() <= 15:
        print("Проверка перебором:", "цикл найден" if cycle else "цикла нет")
    draw(G, cycle, f"{name}: alpha={alpha}, kappa={kappa}"
         + (" (цикл Гамильтона выделен красным)" if cycle else ""), pos)


# ---------------- ЗАДАНИЕ 3: графы а) и б) с рисунков ----------------

def goldner_harary() -> nx.Graph:
    """
    Граф а): граф Гольднера — Харари (11 вершин, максимальный планарный).
    Строится как клеопа треугольной бипирамиды: к каждой из 6 граней
    бипирамиды добавляется вершина, соединённая с тремя вершинами грани.
    """
    G = nx.Graph()
    equator = ["e0", "e1", "e2"]
    G.add_edges_from([("e0", "e1"), ("e1", "e2"), ("e2", "e0")])
    for apex in ("u", "v"):
        for e in equator:
            G.add_edge(apex, e)
    k = 0
    for apex in ("u", "v"):
        for i in range(3):
            face = (apex, equator[i], equator[(i + 1) % 3])
            for w in face:
                G.add_edge(f"f{k}", w)
            k += 1
    return G


def task3():
    # а) граф Гольднера — Харари
    Ga = goldner_harary()
    alpha_a, kappa_a = alpha_kappa(Ga)
    print("=== Граф а) ===")
    report(alpha_a, kappa_a, Ga, pos=nx.planar_layout(Ga), name="G_a")

    # б) граф Петерсена (внешний пятиугольник 0-4, внутренняя звезда 5-9)
    Gb = nx.petersen_graph()
    alpha_b, kappa_b = alpha_kappa(Gb)
    print("\n=== Граф б) ===")
    report(alpha_b, kappa_b, Gb,
           pos=nx.shell_layout(Gb, [list(range(5)), list(range(5, 10))]),
           name="G_b")


# ---------------- ЗАДАНИЕ 4: циклы Гамильтона в K_{n,n} ----------------

def count_hamilton_cycles_knn(n: int) -> int:
    """
    Число различных циклов Гамильтона в полном двудольном графе K_{n,n}
    (циклы считаются без учёта начальной вершины и направления обхода):
        H(n) = n! * (n-1)! / 2,   n >= 2;   для n = 1 цикла нет.
    Вывод: фиксируем a_0, порядок остальных n-1 вершин доли A: (n-1)!,
    порядок вершин доли B: n!, делим на 2 (два направления обхода).
    """
    if n < 2:
        return 0
    return factorial(n) * factorial(n - 1) // 2


def count_by_bruteforce(n: int) -> int:
    """Проверка формулы перебором (только для малых n, n <= 4)."""
    G = nx.complete_bipartite_graph(n, n)
    N = 2 * n
    if n < 2:
        return 0
    total = 0
    path = [0]

    def dfs():
        nonlocal total
        if len(path) == N:
            total += G.has_edge(path[-1], 0)
            return
        for v in G[path[-1]]:
            if v not in path:
                path.append(v)
                dfs()
                path.pop()

    dfs()
    return total // 2            # каждый цикл найден в двух направлениях


def task4():
    n = int(input("Количество вершин в каждой доле n (граф K_nn): "))
    print(f"Число циклов Гамильтона в K_{n},{n} по формуле "
          f"n!*(n-1)!/2 = {count_hamilton_cycles_knn(n)}")
    if 2 <= n <= 4:
        print(f"Проверка перебором: {count_by_bruteforce(n)}")
    if n >= 2:
        G = nx.complete_bipartite_graph(n, n)
        # один из циклов: a0 b0 a1 b1 ... a_{n-1} b_{n-1} a0
        cycle = []
        for i in range(n):
            cycle += [i, n + i]
        cycle.append(0)
        pos = nx.bipartite_layout(G, nodes=range(n))
        draw(G, cycle, f"K_{n},{n}: один из циклов Гамильтона (красный)", pos)


def main():
    print("1 — ввести alpha(G) и kappa(G) вручную")
    print("2 — взять готовый граф (Петерсена, цикл C_n, полный K_n)")
    print("3 — задание 3: графы а) и б) с рисунков")
    print("4 — задание 4: число циклов Гамильтона в K_nn")
    mode = input("Режим: ").strip()

    if mode == "3":
        task3()
        return
    if mode == "4":
        task4()
        return

    if mode == "1":
        alpha = int(input("Характеристическое число alpha(G): "))
        kappa = int(input("Вершинная связность kappa(G): "))
        report(alpha, kappa, build_graph(alpha, kappa))
    else:
        name = input("petersen / cycle / complete: ").strip().lower()
        if name == "petersen":
            G = nx.petersen_graph()
        else:
            n = int(input("n = "))
            G = nx.cycle_graph(n) if name == "cycle" else nx.complete_graph(n)
        alpha, kappa = alpha_kappa(G)
        report(alpha, kappa, G)


if __name__ == "__main__":
    main()