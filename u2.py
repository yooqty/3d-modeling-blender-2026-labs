"""
Лабораторная работа №4. Циклы Эйлера и Гамильтона.
ЗАДАНИЕ 2. Признак Хватала (Хватала - Эрдёша).

Теорема: пусть G - граф с n >= 3 вершинами, alpha(G) - его число независимости
(характеристическое число), kappa(G) - вершинная связность.
Если alpha(G) <= kappa(G), то G - гамильтонов (есть гамильтонов цикл).
(Если alpha(G) <= kappa(G) + 1, то в G есть гамильтонов путь.)

Признак - достаточный, но не необходимый: при alpha > kappa он ничего не говорит.
Например, у простого цикла C6: alpha = 3 > kappa = 2, но цикл Гамильтона есть.

Программа работает в двух режимах:
  1) по заданию: вводятся alpha(G) и kappa(G) (чисел достаточно для признака);
  2) с графом: выбирается граф, alpha и kappa считаются автоматически,
     граф рисуется (для 1 балла за визуализацию).
"""

import sys

import matplotlib.pyplot as plt
import networkx as nx


def chvatal_test(alpha: int, kappa: int) -> bool:
    """Признак Хватала: alpha(G) <= kappa(G)  =>  есть цикл Гамильтона."""
    return alpha <= kappa


def independence_number(graph: nx.Graph) -> int:
    """alpha(G) = размер наибольшего независимого множества
    = размер наибольшей клики в дополнении графа."""
    complement = nx.complement(graph)
    clique, _ = nx.max_weight_clique(complement, weight=None)
    return len(clique)


def vertex_connectivity(graph: nx.Graph) -> int:
    """kappa(G) - вершинная связность (для K_n равна n - 1)."""
    return nx.node_connectivity(graph)


def find_hamiltonian_cycle(graph: nx.Graph):
    """Перебор с возвратом; возвращает список вершин цикла или None."""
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


def draw_graph(graph: nx.Graph, title: str, cycle=None) -> None:
    """Визуализация графа G (найденный гамильтонов цикл - красным)."""
    if nx.check_planarity(graph)[0] and graph.number_of_nodes() > 3:
        pos = nx.planar_layout(graph)
    else:
        pos = nx.circular_layout(graph)
    plt.figure(figsize=(7, 7))
    nx.draw_networkx_nodes(graph, pos, node_color="lightblue", node_size=600)
    nx.draw_networkx_labels(graph, pos)
    nx.draw_networkx_edges(graph, pos, edge_color="gray")
    if cycle:
        nx.draw_networkx_edges(
            graph, pos, edgelist=list(zip(cycle, cycle[1:])),
            edge_color="red", width=2.5,
        )
    plt.title(title)
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def report(alpha: int, kappa: int) -> None:
    """Выводит результат применения признака Хватала."""
    print(f"\nalpha(G) = {alpha}, kappa(G) = {kappa}")
    print(f"Условие Хватала: alpha <= kappa  ->  {alpha} <= {kappa}")
    if chvatal_test(alpha, kappa):
        print("Признак Хватала выполнен: гамильтонов цикл СУЩЕСТВУЕТ.")
    else:
        print("Признак Хватала НЕ выполнен (alpha > kappa): по нему ничего "
              "сказать нельзя.")
        if alpha <= kappa + 1:
            print("(Но alpha <= kappa + 1, значит, гамильтонов ПУТЬ существует.)")


def build_graph() -> nx.Graph:
    """Выбор графа для режима 2."""
    print("\nВыберите граф:")
    print("  1 - граф Петерсена")
    print("  2 - простой цикл C_n")
    print("  3 - полный граф K_n")
    print("  4 - полный двудольный граф K_{m,m}")
    print("  5 - свой граф (список рёбер)")
    choice = input("Ваш выбор: ").strip()
    if choice == "1":
        return nx.petersen_graph()
    if choice == "2":
        return nx.cycle_graph(int(input("n = ")))
    if choice == "3":
        return nx.complete_graph(int(input("n = ")))
    if choice == "4":
        m = int(input("m = "))
        return nx.complete_bipartite_graph(m, m)
    if choice == "5":
        print("Введите рёбра в виде пар через пробел, по одной на строке "
              "(например: 0 1). Пустая строка - конец ввода.")
        graph = nx.Graph()
        while True:
            line = input().strip()
            if not line:
                break
            u, v = line.split()
            graph.add_edge(int(u), int(v))
        return graph
    raise ValueError("Неизвестный пункт меню.")


def main() -> None:
    print("Режим 1: ввод alpha(G) и kappa(G)")
    print("Режим 2: выбор графа (alpha и kappa считаются автоматически, "
          "с визуализацией)")
    mode = input("Выберите режим (1/2): ").strip()

    try:
        if mode == "1":
            alpha = int(input("Введите характеристическое число alpha(G): "))
            kappa = int(input("Введите вершинную связность kappa(G): "))
            if alpha < 1 or kappa < 0:
                raise ValueError("Должно быть alpha >= 1 и kappa >= 0.")
            report(alpha, kappa)
            print("\n(Граф не задан - визуализация доступна в режиме 2.)")
        elif mode == "2":
            graph = build_graph()
            if graph.number_of_nodes() < 3:
                raise ValueError("Нужен граф минимум с 3 вершинами.")
            if not nx.is_connected(graph):
                raise ValueError("Граф несвязный - гамильтонова цикла нет.")
            alpha = independence_number(graph)
            kappa = vertex_connectivity(graph)
            report(alpha, kappa)

            cycle = None
            if graph.number_of_nodes() <= 20:
                cycle = find_hamiltonian_cycle(graph)
                print("Проверка перебором:",
                      "цикл Гамильтона найден." if cycle
                      else "цикла Гамильтона нет.")
            draw_graph(graph, f"Граф G: alpha = {alpha}, kappa = {kappa}", cycle)
        else:
            raise ValueError("Нужно выбрать 1 или 2.")
    except ValueError as err:
        print(f"Ошибка ввода: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()