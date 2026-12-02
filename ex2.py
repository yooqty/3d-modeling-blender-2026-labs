import networkx as nx
import matplotlib.pyplot as plt
from collections import defaultdict

# ============================================================
# 1. ВВОД ГРАФА
# ============================================================

def input_graph():
    """Ввод матрицы смежности с клавиатуры."""
    n = int(input("Введите количество вершин графа: "))
    print("Введите матрицу смежности (n строк по n чисел через пробел):")
    adj = []
    for i in range(n):
        row = list(map(int, input(f"Строка {i+1}: ").split()))
        if len(row) != n:
            raise ValueError("Неверная длина строки матрицы")
        adj.append(row)
    return adj


def input_graph_demo():
    """
    Демонстрационный граф с эйлеровым циклом.
    Вершины: A, B, C, D, E
    Рёбра: A-B, A-C, B-C, B-D, C-D, D-E, E-A, E-C
    Все степени чётные:
      A: B,C,E        -> 3? нет, пересчитаем ниже
    """
    # Граф-пример (все степени чётные, связный) — «бабочка с хвостом»
    vertices = ['A', 'B', 'C', 'D', 'E']
    n = len(vertices)
    adj = [[0]*n for _ in range(n)]

    edges = [
        ('A', 'B'), ('A', 'C'),
        ('B', 'C'), ('B', 'D'),
        ('C', 'D'),
        ('D', 'E'), ('E', 'A'),
        ('E', 'C'),
    ]
    for u, v in edges:
        i, j = vertices.index(u), vertices.index(v)
        adj[i][j] = adj[j][i] = 1
    return vertices, adj


# ============================================================
# 2. ПРОВЕРКА УСЛОВИЙ ЭЙЛЕРОВА ЦИКЛА
# ============================================================

def is_connected(adj):
    """Проверка связности (по ненулевым степеням)."""
    n = len(adj)
    start = next((i for i in range(n) if sum(adj[i]) > 0), None)
    if start is None:
        return True  # пустой граф считаем связным

    visited = [False] * n
    stack = [start]
    visited[start] = True
    while stack:
        u = stack.pop()
        for v in range(n):
            if adj[u][v] and not visited[v]:
                visited[v] = True
                stack.append(v)

    # все вершины с ненулевой степенью должны быть посещены
    for i in range(n):
        if sum(adj[i]) > 0 and not visited[i]:
            return False
    return True


def has_eulerian_cycle(adj):
    """Условие Эйлера: связность + все степени чётные."""
    n = len(adj)
    for i in range(n):
        if sum(adj[i]) % 2 != 0:
            return False
    return is_connected(adj)


# ============================================================
# 3. АЛГОРИТМ ХИЕРХОЛЬЦЕРА (поиск эйлерова цикла)
# ============================================================

def hierholzer(adj):
    """Возвращает эйлеров цикл (список вершин) или None."""
    n = len(adj)
    if not has_eulerian_cycle(adj):
        return None

    # копия матрицы, чтобы не портить исходную
    g = [row[:] for row in adj]

    # старт — любая вершина с ненулевой степенью
    start = next((i for i in range(n) if sum(g[i]) > 0), 0)

    stack = [start]
    circuit = []

    while stack:
        u = stack[-1]
        # ищем любого соседа
        v = next((v for v in range(n) if g[u][v] > 0), None)
        if v is not None:
            # удаляем ребро (u,v) — для мультиграфа уменьшаем на 1
            g[u][v] -= 1
            g[v][u] -= 1
            stack.append(v)
        else:
            circuit.append(stack.pop())

    circuit.reverse()
    return circuit


# ============================================================
# 4. ПОСТРОЕНИЕ ОСТОВА (DFS-дерево)
# ============================================================

def dfs_spanning_tree(adj):
    """Остов графа (DFS-дерево), если граф не является цепью."""
    n = len(adj)
    visited = [False] * n
    tree_edges = []

    def dfs(u):
        visited[u] = True
        for v in range(n):
            if adj[u][v] and not visited[v]:
                tree_edges.append((u, v))
                dfs(v)

    # обход всех компонент (на случай несвязного графа)
    for i in range(n):
        if not visited[i] and sum(adj[i]) > 0:
            dfs(i)

    # проверка: является ли граф цепью?
    # цепь — связный граф, где ровно две вершины степени 1, остальные 2
    degrees = [sum(row) for row in adj]
    ones = sum(1 for d in degrees if d == 1)
    twos = sum(1 for d in degrees if d == 2)
    others = sum(1 for d in degrees if d not in (1, 2))
    is_chain = (ones == 2 and others == 0 and twos == n - 2)

    return tree_edges, is_chain


# ============================================================
# 5. РИСУНОК
# ============================================================

def draw_graph(vertices, adj, tree_edges=None, title="Граф"):
    G = nx.Graph()
    G.add_nodes_from(vertices)

    # все рёбра
    n = len(adj)
    for i in range(n):
        for j in range(i + 1, n):
            if adj[i][j]:
                G.add_edge(vertices[i], vertices[j])

    # позиции — круг
    import math
    pos = {}
    for k, v in enumerate(vertices):
        angle = 2 * math.pi * k / len(vertices)
        pos[v] = (math.cos(angle), math.sin(angle))

    plt.figure(figsize=(7, 6))

    # если есть остов — выделяем его рёбра жирным
    if tree_edges is not None:
        tree_edge_names = [(vertices[u], vertices[v]) for u, v in tree_edges]
        other_edges = [e for e in G.edges() if e not in tree_edge_names
                       and (e[1], e[0]) not in tree_edge_names]
        nx.draw_networkx_edges(G, pos, edgelist=other_edges,
                               edge_color='lightgray', width=1.5)
        nx.draw_networkx_edges(G, pos, edgelist=tree_edge_names,
                               edge_color='red', width=3)
    else:
        nx.draw_networkx_edges(G, pos, edge_color='gray', width=1.5)

    nx.draw_networkx_nodes(G, pos, node_size=1200,
                           node_color='lightblue', edgecolors='black')
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight='bold')

    plt.title(title)
    plt.axis('off')
    plt.tight_layout()
    plt.show()


# ============================================================
# 6. MAIN
# ============================================================

def main():
    print("Выберите способ ввода графа:")
    print("  1 — ввести вручную")
    print("  2 — демонстрационный граф с эйлеровым циклом")
    choice = input("Ваш выбор (1/2): ").strip()

    if choice == '1':
        n = int(input("Введите количество вершин: "))
        vertices = []
        for i in range(n):
            name = input(f"Имя вершины {i+1}: ").strip()
            vertices.append(name)
        print("Введите матрицу смежности:")
        adj = []
        for i in range(n):
            row = list(map(int, input(f"Строка {i+1}: ").split()))
            if len(row) != n:
                raise ValueError("Неверная длина строки")
            adj.append(row)
    else:
        vertices, adj = input_graph_demo()
        print("\nДемонстрационный граф:")
        print("Вершины:", vertices)
        print("Матрица смежности:")
        for row in adj:
            print("  ", row)

    # --- Проверка и поиск эйлерова цикла ---
    print("\n=== Проверка эйлерова цикла ===")
    degrees = [sum(row) for row in adj]
    print("Степени вершин:", dict(zip(vertices, degrees)))

    if has_eulerian_cycle(adj):
        print("Граф имеет эйлеров цикл ✓")
        cycle = hierholzer(adj)
        cycle_names = [vertices[i] for i in cycle]
        print("Эйлеров цикл:", " → ".join(cycle_names))
    else:
        print("Эйлеров цикл ОТСУТСТВУЕТ ✗")
        odd = [vertices[i] for i in range(len(adj)) if degrees[i] % 2 != 0]
        if odd:
            print("Вершины с нечётной степенью:", odd)
        if not is_connected(adj):
            print("Граф несвязный.")

    # --- Остов, если граф не цепь ---
    print("\n=== Остов графа ===")
    tree_edges, is_chain = dfs_spanning_tree(adj)
    if is_chain:
        print("Граф является цепью — остов не строим (по условию).")
        draw_graph(vertices, adj, title="Граф (цепь)")
    else:
        tree_names = [(vertices[u], vertices[v]) for u, v in tree_edges]
        print("Рёбра остова (DFS-дерево):")
        for e in tree_names:
            print(f"  {e[0]} — {e[1]}")
        draw_graph(vertices, adj, tree_edges,
                   title="Остов графа (красным)")


if __name__ == "__main__":
    main()