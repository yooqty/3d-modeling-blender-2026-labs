"""
Лабораторная работа №4. Циклы Эйлера и Гамильтона.
ЗАДАНИЕ 4. Количество гамильтоновых циклов в полном двудольном графе K_{n,n}.

Формула (n >= 2):  H(K_{n,n}) = n! * (n-1)! / 2

Вывод формулы:
  Цикл чередует вершины долей A и B: a1 b1 a2 b2 ... an bn (и назад в a1).
  - порядок вершин доли A на цикле:  n! способов;
  - порядок вершин доли B между ними: n! способов;
  - всего n! * n! последовательностей. Но один и тот же цикл получается
    из n циклических сдвигов (начало в любой вершине A) -> делим на n;
  - и из 2 направлений обхода -> делим на 2.
  Итого: n! * n! / (2n) = n! * (n-1)! / 2.

Ввод:  n - число вершин в каждой доле (всего вершин 2n).
Вывод: количество гамильтоновых циклов в K_{n,n}.
"""
import math
import matplotlib

import matplotlib.pyplot as plt
import networkx as nx


def count_hamiltonian_cycles(n: int) -> int:
    """Число гамильтоновых циклов в K_{n,n} по формуле n!(n-1)!/2."""
    if n < 2:
        return 0  # при n = 1 граф K_{1,1} - одно ребро, цикла нет
    return math.factorial(n) * math.factorial(n - 1) // 2


def count_by_bruteforce(n: int) -> int:
    """Проверка полным перебором (для малых n): считаем циклы поиском в глубину."""
    if n < 2:
        return 0
    G = nx.complete_bipartite_graph(n, n)
    total = 2 * n
    start = 0
    directed = 0

    def dfs(v, visited):
        nonlocal directed
        if len(visited) == total:
            if G.has_edge(v, start):
                directed += 1
            return
        for u in G[v]:
            if u not in visited:
                visited.add(u)
                dfs(u, visited)
                visited.remove(u)

    dfs(start, {start})
    return directed // 2  # каждый цикл посчитан в двух направлениях


def draw_hamiltonian_cycle(n: int, filename: str = "Knn_hamilton_cycle.png"):
    """Рисует K_{n,n} и выделяет один гамильтонов цикл a0-b0-a1-b1-...-a(n-1)-b(n-1)-a0."""
    G = nx.complete_bipartite_graph(n, n)  # доля A: 0..n-1, доля B: n..2n-1
    pos = nx.bipartite_layout(G, nodes=range(n))

    cycle = []
    for i in range(n):
        cycle += [i, n + i]
    cycle_edges = [(cycle[i], cycle[(i + 1) % len(cycle)]) for i in range(len(cycle))]

    labels = {i: f"a{i + 1}" for i in range(n)}
    labels.update({n + i: f"b{i + 1}" for i in range(n)})
    colors = ["#f4a261"] * n + ["#8ecae6"] * n

    plt.figure(figsize=(7, 6))
    nx.draw_networkx_edges(G, pos, edge_color="lightgray", width=1)
    nx.draw_networkx_edges(G, pos, edgelist=cycle_edges, edge_color="red", width=2.5)
    nx.draw_networkx_nodes(G, pos, node_color=colors, node_size=700, edgecolors="black")
    nx.draw_networkx_labels(G, pos, labels, font_size=11)
    plt.title(f"Гамильтонов цикл в K{n},{n} (красный)")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(filename, dpi=150)
    plt.show()


if __name__ == "__main__":
    n = int(input("Введите n (число вершин в каждой доле K_nn): "))

    result = count_hamiltonian_cycles(n)
    print(f"Количество гамильтоновых циклов в K_{n},{n}: {result}")

    # Проверка перебором (только для малых n, иначе слишком долго)
    if 2 <= n <= 5:
        print(f"Проверка перебором: {count_by_bruteforce(n)}")

    if n >= 2:
        draw_hamiltonian_cycle(n)