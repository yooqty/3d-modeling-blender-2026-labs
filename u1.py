"""
Лабораторная работа №4. Циклы Эйлера и Гамильтона.
ЗАДАНИЕ 1. Признак Дирака для регулярного графа Rn.

Теорема Дирака: если граф G имеет n >= 3 вершин и степень каждой вершины
не меньше n/2, то G - гамильтонов (содержит гамильтонов цикл).

Для регулярного графа степень всех вершин равна d, поэтому условие: d >= n/2.
Признак Дирака - ДОСТАТОЧНЫЙ, но не необходимый: если d < n/2, то он ничего
не говорит о наличии цикла (цикл может существовать, например, в простом
цикле C_n, где d = 2).
"""

import sys

import matplotlib.pyplot as plt
import networkx as nx


def check_input(n: int, d: int) -> None:
    """Проверяет, что регулярный граф с такими параметрами существует."""
    if n < 3:
        raise ValueError("Для гамильтонова цикла нужно n >= 3.")
    if d < 0 or d > n - 1:
        raise ValueError(f"Степень d должна быть в диапазоне 0..{n - 1}.")
    if (n * d) % 2 != 0:
        raise ValueError(
            "Регулярного графа не существует: произведение n*d должно быть чётным "
            "(сумма степеней = 2 * число рёбер)."
        )


def dirac_test(n: int, d: int) -> bool:
    """Признак Дирака для d-регулярного графа: d >= n/2  <=>  2*d >= n."""
    return 2 * d >= n


def find_hamiltonian_cycle(graph: nx.Graph):
    """
    Поиск гамильтонова цикла перебором с возвратом (для проверки случая,
    когда признак Дирака не сработал). Возвращает список вершин или None.
    """
    nodes = list(graph.nodes)
    n = len(nodes)
    start = nodes[0]
    path = [start]
    visited = {start}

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


def draw_graph(graph: nx.Graph, n: int, d: int, cycle=None, title_suffix="") -> None:
    """Визуализация графа Rn (цикл, если найден, выделяется красным)."""
    pos = nx.circular_layout(graph)
    plt.figure(figsize=(7, 7))
    nx.draw_networkx_nodes(graph, pos, node_color="lightblue", node_size=600)
    nx.draw_networkx_labels(graph, pos)
    nx.draw_networkx_edges(graph, pos, edge_color="gray", alpha=0.6)
    if cycle:
        cycle_edges = list(zip(cycle, cycle[1:]))
        nx.draw_networkx_edges(
            graph, pos, edgelist=cycle_edges, edge_color="red", width=2.5
        )
    plt.title(f"Регулярный граф R_{n}: n = {n}, d = {d}. {title_suffix}")
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def main() -> None:
    try:
        n = int(input("Введите количество вершин n: "))
        d = int(input("Введите степень вершин d: "))
        check_input(n, d)
    except ValueError as err:
        print(f"Ошибка ввода: {err}")
        sys.exit(1)

    print(f"\nУсловие Дирака: d >= n/2  ->  {d} >= {n / 2}")

    # Строим регулярный граф (случайный d-регулярный граф на n вершинах)
    graph = nx.random_regular_graph(d, n, seed=1)

    cycle = None
    if dirac_test(n, d):
        print("Признак Дирака выполнен: гамильтонов цикл СУЩЕСТВУЕТ.")
        cycle = find_hamiltonian_cycle(graph)  # для наглядности на рисунке
        suffix = "Гамильтонов цикл есть (Дирак)"
    else:
        print("Признак Дирака НЕ выполнен (d < n/2): по нему ничего сказать нельзя.")
        if n <= 20:  # перебор допустим только для небольших графов
            cycle = find_hamiltonian_cycle(graph)
            if cycle:
                print("Прямой перебор: в построенном графе цикл Гамильтона найден.")
                suffix = "Цикл найден перебором"
            else:
                print("Прямой перебор: в построенном графе цикла Гамильтона нет.")
                suffix = "Цикла нет (перебор)"
        else:
            print("Граф большой, перебор не выполняется.")
            suffix = "Признак Дирака не выполнен"

    draw_graph(graph, n, d, cycle, suffix)


if __name__ == "__main__":
    main()