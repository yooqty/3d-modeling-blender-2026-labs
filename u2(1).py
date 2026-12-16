"""
Лабораторная работа №4. Циклы Эйлера и Гамильтона.
ЗАДАНИЕ 2. Признак Хватала (Хватала - Эрдёша).

Теорема: пусть G - граф с n >= 3 вершинами, alpha(G) - характеристическое
число (число независимости), kappa(G) - вершинная связность.
Если alpha(G) <= kappa(G), то G - гамильтонов (есть цикл Гамильтона).
(Если alpha(G) <= kappa(G) + 1, то в G есть гамильтонов путь.)

Признак - достаточный, но не необходимый: при alpha > kappa он ничего не
говорит о наличии цикла.

Ввод: alpha(G) и kappa(G).
Вывод: наличие цикла Гамильтона + визуализация графа G с такими alpha и kappa.

Для визуализации строится пример графа с заданными alpha и kappa:
  - alpha = 1: полный граф K_{kappa+1};
  - alpha >= 2: ядро K_kappa (клика из kappa вершин), соединённое со всеми
    вершинами alpha непересекающихся рёбер (клик K_2).
    Тогда независимое множество - по одной вершине из каждой клики
    (alpha(G) = alpha), а чтобы разбить граф, надо удалить всё ядро
    (kappa(G) = kappa).
Это один из многих графов с такими параметрами.
"""

import sys

import matplotlib.pyplot as plt
import networkx as nx


def chvatal_test(alpha: int, kappa: int) -> bool:
    """Признак Хватала: alpha(G) <= kappa(G)  =>  есть цикл Гамильтона."""
    return alpha <= kappa


def build_graph(alpha: int, kappa: int):
    """Строит граф с заданными alpha и kappa.
    Возвращает (граф, список вершин ядра)."""
    if alpha == 1:
        return nx.complete_graph(kappa + 1), []
    graph = nx.Graph()
    core = [f"c{i}" for i in range(kappa)]
    graph.add_nodes_from(core)
    for i in range(alpha):
        a, b = f"a{i}", f"b{i}"
        graph.add_edge(a, b)                 # клика K_2
        for c in core:                       # ядро соединено со всеми
            graph.add_edge(c, a)
            graph.add_edge(c, b)
    for i, u in enumerate(core):             # ядро - клика
        for v in core[i + 1:]:
            graph.add_edge(u, v)
    return graph, core


def independence_number(graph: nx.Graph) -> int:
    """alpha(G) = наибольшая клика в дополнении графа."""
    clique, _ = nx.max_weight_clique(nx.complement(graph), weight=None)
    return len(clique)


def find_hamiltonian_cycle(graph: nx.Graph):
    """Перебор с возвратом; возвращает вершины цикла или None."""
    nodes = list(graph.nodes)
    n = len(nodes)
    start = nodes[0]
    path, visited = [start], {start}

    def backtrack() -> bool:
        if len(path) == n:
            return graph.has_edge(path[-1], start)
        for v in graph[path[-1]]:
            if v not in visited:
                visited.add(v)
                path.append(v)
                if backtrack():
                    return True
                path.pop()
                visited.remove(v)
        return False

    return path + [start] if backtrack() else None


def draw_graph(graph, core, alpha, kappa, has_cycle, cycle=None) -> None:
    """Визуализация графа G (цикл Гамильтона, если он есть, - красным)."""
    if core:
        others = [v for v in graph.nodes if v not in core]
        pos = nx.shell_layout(graph, nlist=[core, others])
    else:
        pos = nx.circular_layout(graph)
    colors = ["orange" if v in core else "lightblue" for v in graph.nodes]

    plt.figure(figsize=(7, 7))
    nx.draw_networkx_edges(graph, pos, edge_color="gray", alpha=0.6)
    if cycle:
        nx.draw_networkx_edges(graph, pos, edgelist=list(zip(cycle, cycle[1:])),
                               edge_color="red", width=2.5)
    nx.draw_networkx_nodes(graph, pos, node_color=colors, node_size=600)
    nx.draw_networkx_labels(graph, pos, font_size=8)
    verdict = ("цикл Гамильтона есть" if has_cycle
               else "признак не выполнен")
    plt.title(f"Граф G: alpha = {alpha}, kappa = {kappa} ({verdict})")
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def main() -> None:
    try:
        alpha = int(input("Введите характеристическое число alpha(G): "))
        kappa = int(input("Введите вершинную связность kappa(G): "))
        if alpha < 1 or kappa < 0:
            raise ValueError("Должно быть alpha >= 1 и kappa >= 0.")
        graph, core = build_graph(alpha, kappa)
        if graph.number_of_nodes() < 3:
            raise ValueError("Для таких параметров граф получается меньше "
                             "чем с 3 вершинами (признак требует n >= 3).")
    except ValueError as err:
        print(f"Ошибка ввода: {err}")
        sys.exit(1)

    print(f"\nalpha(G) = {alpha}, kappa(G) = {kappa}")
    print(f"Условие Хватала: alpha <= kappa  ->  {alpha} <= {kappa}")

    has_cycle = chvatal_test(alpha, kappa)
    cycle = None
    if has_cycle:
        print("Признак Хватала выполнен: гамильтонов цикл СУЩЕСТВУЕТ.")
        cycle = find_hamiltonian_cycle(graph)  # для наглядности на рисунке
    else:
        print("Признак Хватала НЕ выполнен (alpha > kappa): по нему ничего "
              "сказать нельзя.")
        if alpha <= kappa + 1:
            print("(Но alpha <= kappa + 1, значит, гамильтонов ПУТЬ существует.)")

    print(f"\nНарисован пример графа с такими параметрами: "
          f"{graph.number_of_nodes()} вершин, {graph.number_of_edges()} рёбер.")
    draw_graph(graph, core, alpha, kappa, has_cycle, cycle)


if __name__ == "__main__":
    main()