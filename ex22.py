import networkx as nx
import matplotlib.pyplot as plt
from collections import defaultdict

# ============================================================
# 1. НАБОР ГРАФОВ (варианты, из которых выбирает преподаватель)
# ============================================================
# Каждый граф задаётся списком рёбер (u, v). Вершины — строки.
GRAPHS = {
    1: {
        "name": "Граф из Задания 1 (A,B,C,D,E,F)",
        "edges": [
            ('A','B'), ('A','C'), ('B','E'), ('B','C'),
            ('C','D'), ('C','E'), ('E','D'), ('E','F'), ('D','F')
        ],
        "pos": {
            'A': (0, 1), 'B': (1, 2), 'C': (1, 0),
            'E': (2, 2), 'D': (2, 0), 'F': (3, 1)
        }
    },
    2: {
        "name": "Эйлеров граф — «бабочка» (все степени чётные)",
        "edges": [
            ('A','B'), ('B','C'), ('C','A'),      # треугольник ABC
            ('C','D'), ('D','E'), ('E','C'),      # треугольник CDE
            ('A','D')                              # связка
        ],
        "pos": {
            'A': (0, 1), 'B': (1, 2), 'C': (2, 1),
            'D': (1, 0), 'E': (3, 1)
        }
    },
    3: {
        "name": "Неэйлеров граф (есть вершины нечётной степени)",
        "edges": [
            ('A','B'), ('B','C'), ('C','D'), ('D','A'), ('A','C')
        ],
        "pos": {
            'A': (0, 1), 'B': (1, 2), 'C': (2, 1), 'D': (1, 0)
        }
    },
}

# ============================================================
# 2. ПОСТРОЕНИЕ МАТРИЦЫ СМЕЖНОСТИ
# ============================================================
def build_adj_matrix(vertices, edges):
    idx = {v: i for i, v in enumerate(vertices)}
    n = len(vertices)
    M = [[0] * n for _ in range(n)]
    for u, v in edges:
        i, j = idx[u], idx[v]
        M[i][j] += 1
        M[j][i] += 1  # неориентированный граф
    return M, idx

def print_matrix(vertices, M, title="Матрица смежности"):
    print(f"\n{title}:")
    print("     " + " ".join(f"{v:>3}" for v in vertices))
    for i, row in enumerate(M):
        print(f"{vertices[i]:>4} " + " ".join(f"{x:>3}" for x in row))

# ============================================================
# 3. ПРОВЕРКА УСЛОВИЙ ЭЙЛЕРОВА ЦИКЛА
# ============================================================
def is_connected(vertices, M):
    """Проверка связности (обход в глубину) для неориентированного графа."""
    n = len(vertices)
    visited = [False] * n
    def dfs(v):
        visited[v] = True
        for u in range(n):
            if M[v][u] > 0 and not visited[u]:
                dfs(u)
    # находим первую вершину со степенью > 0
    start = next((i for i in range(n) if sum(M[i]) > 0), None)
    if start is None:
        return True  # граф без рёбер считаем связным (тривиально)
    dfs(start)
    return all(visited[i] or sum(M[i]) == 0 for i in range(n))

def degrees(vertices, M):
    return [sum(row) for row in M]

def has_euler_cycle(vertices, M):
    degs = degrees(vertices, M)
    if not is_connected(vertices, M):
        return False, "граф несвязен"
    odd = [v for v, d in zip(vertices, degs) if d % 2 != 0]
    if odd:
        return False, f"вершины нечётной степени: {odd}"
    return True, "все степени чётные и граф связен"

# ============================================================
# 4. АЛГОРИТМ ХИРХОЛЬЦЕРА (поиск эйлерова цикла)
# ============================================================
def euler_cycle(vertices, M):
    """Возвращает эйлеров цикл как список вершин или None."""
    n = len(vertices)
    # копия матрицы (мультиграф учитывается)
    A = [row[:] for row in M]
    # стартовая вершина с ненулевой степенью
    start = next((i for i in range(n) if sum(A[i]) > 0), None)
    if start is None:
        return []  # пустой граф

    stack = [start]
    cycle = []
    while stack:
        v = stack[-1]
        # ищем любого соседа
        u = next((u for u in range(n) if A[v][u] > 0), None)
        if u is not None:
            A[v][u] -= 1
            A[u][v] -= 1
            stack.append(u)
        else:
            cycle.append(stack.pop())
    cycle.reverse()
    return cycle

# ============================================================
# 5. ОСТОВ (DFS-дерево), отличный от цепи
# ============================================================
def build_spanning_tree(vertices, M):
    """DFS-остов. Возвращает список рёбер остова."""
    n = len(vertices)
    visited = [False] * n
    tree_edges = []
    def dfs(v):
        visited[v] = True
        for u in range(n):
            if M[v][u] > 0 and not visited[u]:
                tree_edges.append((vertices[v], vertices[u]))
                dfs(u)
    start = next((i for i in range(n) if sum(M[i]) > 0), 0)
    dfs(start)
    return tree_edges

def is_chain(vertices, tree_edges):
    """Проверка: является ли остов цепью (все степени ≤ 2 и связен)."""
    deg = defaultdict(int)
    for u, v in tree_edges:
        deg[u] += 1
        deg[v] += 1
    return max(deg.values()) <= 2 if deg else True

# ============================================================
# 6. РИСОВАНИЕ ГРАФА И ОСТОВА
# ============================================================
def draw_graph(vertices, edges, pos, title, edge_color='gray',
               highlight_edges=None, filename=None):
    G = nx.Graph()
    G.add_nodes_from(vertices)
    G.add_edges_from(edges)

    plt.figure(figsize=(8, 6))
    nx.draw_networkx_nodes(G, pos, node_size=1300,
                           node_color='lightblue', edgecolors='black')
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight='bold')
    nx.draw_networkx_edges(G, pos, width=2, edge_color=edge_color)

    if highlight_edges:
        H = nx.Graph()
        H.add_nodes_from(vertices)
        H.add_edges_from(highlight_edges)
        nx.draw_networkx_edges(H, pos, width=3,
                               edge_color='red', style='dashed')

    plt.title(title)
    plt.axis('off')
    plt.tight_layout()
    if filename:
        plt.savefig(filename, dpi=150)
    plt.show()

# ============================================================
# 7. ОСНОВНОЙ СЦЕНАРИЙ
# ============================================================
def main():
    print("Доступные графы:")
    for k, g in GRAPHS.items():
        print(f"  {k}. {g['name']}")

    choice = int(input("\nВведите номер выбранного преподавателем графа: "))
    graph = GRAPHS[choice]
    edges = graph["edges"]
    pos = graph["pos"]

    # Собираем все вершины графа
    vertices = sorted({v for e in edges for v in e})
    M, idx = build_adj_matrix(vertices, edges)

    print(f"\nВыбран граф: {graph['name']}")
    print(f"Вершины: {vertices}")
    print_matrix(vertices, M)

    # --- Поиск эйлеровых циклов по матрице смежности ---
    print("\n=== Проверка эйлерова цикла ===")
    ok, reason = has_euler_cycle(vertices, M)
    degs = degrees(vertices, M)
    print(f"Степени вершин: {dict(zip(vertices, degs))}")
    print(f"Условие: {reason}")

    if ok:
        cyc = euler_cycle(vertices, M)
        print("Эйлеров цикл найден:")
        print("  " + " -> ".join(vertices[i] for i in cyc))
    else:
        print("Эйлеров цикл ОТСУТСТВУЕТ.")

    # --- Рисунок исходного графа ---
    draw_graph(
        vertices, edges, pos,
        title=f"Граф №{choice}: {graph['name']}",
        filename=f"graph_{choice}.png"
    )

    # --- Остов, отличный от цепи ---
    print("\n=== Остов графа (DFS) ===")
    tree = build_spanning_tree(vertices, M)
    print("Рёбра остова:", tree)

    if is_chain(vertices, tree):
        print("Внимание: полученный остов является цепью.")
        # Пробуем BFS-остов — часто даёт не-цепь
        G = nx.Graph()
        G.add_nodes_from(vertices)
        G.add_edges_from(edges)
        bfs = list(nx.bfs_tree(G, source=vertices[0]).edges())
        if bfs and not is_chain(vertices, bfs):
            tree = bfs
            print("Использован BFS-остов (не цепь):", tree)
        else:
            print("Оба остова — цепи; рисую DFS-остов.")
    else:
        print("Остов не является цепью — подходит по условию.")

    draw_graph(
        vertices, edges, pos,
        title=f"Остов выбранного графа №{choice}",
        edge_color='lightgray',
        highlight_edges=tree,
        filename=f"spanning_tree_{choice}.png"
    )

    print("\nГотово. Рисунки сохранены в файлы graph_*.png и spanning_tree_*.png")


if __name__ == "__main__":
    main()