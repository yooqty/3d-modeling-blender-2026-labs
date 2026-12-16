"""
Лабораторная работа №4. ЗАДАНИЕ 5
Характеристическое число (число независимости) α(G)
для простого цикла C_n и полного графа K_n.

α(G) - наибольшее количество попарно несмежных вершин графа.

Формулы:
    α(C_n) = floor(n / 2)   (n >= 3)
    α(K_n) = 1
"""

from itertools import combinations

import matplotlib.pyplot as plt
import networkx as nx


# ---------- Расчёт по формулам ----------
def alpha_cycle(n: int) -> int:
    """Характеристическое число простого цикла C_n."""
    return n // 2


def alpha_complete(n: int) -> int:
    """Характеристическое число полного графа K_n."""
    return 1


# ---------- Проверка перебором (для небольших n) ----------
def alpha_bruteforce(G: nx.Graph):
    """Находит наибольшее независимое множество полным перебором.
    Возвращает (α, множество вершин)."""
    nodes = list(G.nodes)
    for k in range(len(nodes), 0, -1):
        for subset in combinations(nodes, k):
            if all(not G.has_edge(u, v) for u, v in combinations(subset, 2)):
                return k, set(subset)
    return 0, set()


# ---------- Независимые множества для раскраски на рисунке ----------
def independent_set_cycle(n: int) -> set:
    """Вершины 0, 2, 4, ... - независимое множество размера floor(n/2)."""
    return set(range(0, 2 * (n // 2), 2))


def independent_set_complete(n: int) -> set:
    """В K_n независимое множество - любая одна вершина."""
    return {0}


# ---------- Визуализация ----------
def draw_graph(ax, G, indep, pos, title):
    colors = ["tomato" if v in indep else "lightgray" for v in G.nodes]
    nx.draw(G, pos, ax=ax, with_labels=True, node_color=colors,
            node_size=700, edge_color="steelblue", width=1.5,
            font_size=11, font_weight="bold")
    ax.set_title(title)


def main():
    n = int(input("Введите количество вершин n (n >= 3): "))
    if n < 3:
        print("Для простого цикла нужно n >= 3.")
        return

    a_cycle = alpha_cycle(n)
    a_complete = alpha_complete(n)

    print(f"Характеристическое число простого цикла C_{n}: α = {a_cycle}")
    print(f"Характеристическое число полного графа K_{n}: α = {a_complete}")

    # Построение графов
    C = nx.cycle_graph(n)
    K = nx.complete_graph(n)

    # Проверка перебором для небольших n (чтобы не считать долго)
    if n <= 16:
        assert alpha_bruteforce(C)[0] == a_cycle
        assert alpha_bruteforce(K)[0] == a_complete
        print("Проверка полным перебором: результат совпал с формулами.")

    # Рисунок: красным выделено наибольшее независимое множество
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))
    draw_graph(axes[0], C, independent_set_cycle(n), nx.circular_layout(C),
               f"Простой цикл C_{n}, α = {a_cycle}")
    draw_graph(axes[1], K, independent_set_complete(n), nx.circular_layout(K),
               f"Полный граф K_{n}, α = {a_complete}")
    fig.suptitle("Красным выделено наибольшее независимое множество вершин")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()