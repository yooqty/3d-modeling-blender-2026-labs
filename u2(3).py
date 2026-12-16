"""
Лабораторная работа №4. Задание 2. Признак Хватала (Хватала — Эрдёша).

Теорема: если вершинная связность графа не меньше его числа независимости,
    kappa(G) >= alpha(G)   (и n >= 3),
то граф G гамильтонов. Это ДОСТАТОЧНОЕ условие:
при kappa < alpha признак ответа не даёт.

Ввод:   характеристическое число alpha(G) и вершинная связность kappa(G)
Вывод:  наличие цикла Гамильтона + визуализация графа G
"""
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


def draw(G: nx.Graph, cycle, title: str):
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


def report(alpha: int, kappa: int, G: nx.Graph):
    print(f"alpha(G) = {alpha}, kappa(G) = {kappa}")
    if chvatal_criterion(alpha, kappa):
        print(f"Признак Хватала ВЫПОЛНЯЕТСЯ: kappa >= alpha ({kappa} >= {alpha})")
        print("Вывод: цикл Гамильтона СУЩЕСТВУЕТ")
    else:
        print(f"Признак Хватала НЕ ВЫПОЛНЯЕТСЯ: kappa < alpha ({kappa} < {alpha})")
        print("Вывод: признак ответа не даёт (цикл может как существовать, так и нет)")
    cycle = find_hamilton_cycle(G) if G.number_of_nodes() <= 15 else None
    if G.number_of_nodes() <= 15:
        print("Проверка перебором:", "цикл найден" if cycle else "цикла нет")
    draw(G, cycle, f"G: alpha={alpha}, kappa={kappa}"
         + (" (цикл Гамильтона выделен красным)" if cycle else ""))


def main():
    print("1 — ввести alpha(G) и kappa(G) вручную")
    print("2 — взять готовый граф (Петерсена, цикл C_n, полный K_n)")
    mode = input("Режим: ").strip()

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