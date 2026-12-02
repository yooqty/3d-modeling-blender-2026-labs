import networkx as nx
import matplotlib.pyplot as plt
from collections import defaultdict

# ============================================================
# 1. ОПИСАНИЕ ГРАФОВ С КАРТИНКИ (a, б, в, г)
# ============================================================
# Вершины обозначены буквами (a, b, c...), ребра заданы парами.
# Координаты подобраны так, чтобы рисунок был похож на исходный.

GRAPHS = {
    'а': {
        "name": "Граф а) (Пентаграмма с внутренними связями)",
        "edges": [
            ('a','b'), ('b','c'), ('c','d'), ('d','e'), ('e','a'), # внешний пятиугольник
            ('f','g'), ('g','h'), ('f','i'), ('g','j'), ('h','j'), # внутренний
            ('a','f'), ('a','i'), ('b','c'), ('b','f'), ('c','d'),
            ('d','h'), ('d','g'), ('e','h'), ('e','j'), ('f','c'),
            ('g','b'), ('i','e'), ('j','e'), ('f','g'), ('g','h')
        ],
        "pos": {
            'b': (1.5, 2.5), 'e': (3.0, 1.8), 'a': (0.0, 1.8),
            'c': (1.8, 1.6), 'd': (2.7, 1.6),
            'f': (0.8, 1.2), 'h': (2.2, 1.2), 'g': (1.5, 0.8),
            'i': (0.5, 0.5), 'j': (2.5, 0.5)
        }
    },
    'б': {
        "name": "Граф б) (Ромбовидный/звездообразный)",
        "edges": [
            ('c','f'), ('c','d'), ('c','b'),
            ('f','b'), ('f','d'), ('f','g'), ('f','j'),
            ('d','e'), ('d','j'),
            ('b','a'), ('b','g'),
            ('g','a'), ('g','i'),
            ('j','e'), ('j','i'),
            ('a','f'), ('e','f'), ('i','f'), ('a','e'), ('g','j')
        ],
        "pos": {
            'c': (1.5, 2.0), 'i': (1.5, 0.0), 
            'a': (0.0, 1.0), 'e': (3.0, 1.0),
            'b': (1.0, 1.3), 'd': (2.0, 1.3),
            'f': (1.5, 1.0), 'g': (1.0, 0.7), 'j': (2.0, 0.7)
        }
    },
    'в': {
        "name": "Граф в) (Пентаграмма с перекрестиями)",
        "edges": [
            ('a','e'), ('a','b'), ('b','c'), ('c','d'), ('d','e'), # внешний
            ('a','f'), ('f','h'), ('h','d'), ('d','i'), ('i','e'), ('e','j'), ('j','b'), ('b','g'), ('g','a'), # звезда
            ('f','g'), ('g','h'), ('h','i'), ('i','j'), ('j','f'), # внутренний
            ('f','c'), ('g','d'), ('h','e'), ('i','a'), ('j','b')
        ],
        "pos": {
            'a': (1.5, 2.5), 'b': (3.0, 1.8), 'c': (2.4, 0.2), 
            'd': (0.6, 0.2), 'e': (0.0, 1.8),
            'f': (1.5, 1.8), 'g': (2.0, 1.3), 'h': (1.5, 0.8), 
            'i': (1.0, 1.3), 'j': (1.0, 0.8) # j чуть смещен для наглядности
        }
    },
    'г': {
        "name": "Граф г) (Бабочка с перекрестием)",
        "edges": [
            ('a','b'), ('a','c'), ('a','d'),
            ('b','c'), ('b','d'), 
            ('c','d'), ('c','e'), ('d','e')
        ],
        "pos": {
            'a': (1.5, 2.0), 'b': (0.0, 1.0), 
            'd': (2.0, 1.0), 'c': (1.5, 0.0), 
            'e': (4.0, 1.0)
        }
    }
}

# ============================================================
# 2. РАБОТА С МАТРИЦЕЙ СМЕЖНОСТИ
# ============================================================
def build_adj_matrix(vertices, edges):
    idx = {v: i for i, v in enumerate(vertices)}
    n = len(vertices)
    M = [[0] * n for _ in range(n)]
    for u, v in edges:
        i, j = idx[u], idx[v]
        M[i][j] += 1
        M[j][i] += 1  # для неориентированного графа
    return M, idx

def print_matrix(vertices, M, title="Матрица смежности"):
    print(f"\n{title}:")
    print("     " + " ".join(f"{v:>3}" for v in vertices))
    for i, row in enumerate(M):
        print(f"{vertices[i]:>4} " + " ".join(f"{x:>3}" for x in row))

# ============================================================
# 3. ПРОВЕРКА ЭЙЛЕРОВА ЦИКЛА
# ============================================================
def is_connected(vertices, M):
    n = len(vertices)
    visited = [False] * n
    def dfs(v):
        visited[v] = True
        for u in range(n):
            if M[v][u] > 0 and not visited[u]:
                dfs(u)
    start = next((i for i in range(n) if sum(M[i]) > 0), None)
    if start is None:
        return True
    dfs(start)
    return all(visited[i] or sum(M[i]) == 0 for i in range(n))

def degrees(vertices, M):
    return [sum(row) for row in M]

def has_euler_cycle(vertices, M):
    if not is_connected(vertices, M):
        return False, "граф несвязен"
    odd = [v for v, d in zip(vertices, degrees(vertices, M)) if d % 2 != 0]
    if odd:
        return False, f"вершины нечётной степени: {odd}"
    return True, "все степени чётные, граф связен"

# ============================================================
# 4. АЛГОРИТМ ХИРХОЛЬЦЕРА (ПОИСК ЭЙЛЕРОВА ЦИКЛА)
# ============================================================
def euler_cycle(vertices, M):
    n = len(vertices)
    A = [row[:] for row in M]
    start = next((i for i in range(n) if sum(A[i]) > 0), None)
    if start is None:
        return []

    stack = [start]
    cycle = []
    while stack:
        v = stack[-1]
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
# 5. ОСТОВ, ОТЛИЧНЫЙ ОТ ЦЕПИ
# ============================================================
def build_spanning_tree(vertices, M):
    """DFS-остов."""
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
    """Проверка: является ли остов цепью (макс. степень <= 2)."""
    deg = defaultdict(int)
    for u, v in tree_edges:
        deg[u] += 1
        deg[v] += 1
    return max(deg.values()) <= 2 if deg else True

def get_non_chain_tree(vertices, edges):
    """Пытается построить остов, не являющийся цепью (сначала DFS, потом BFS)."""
    G = nx.Graph()
    G.add_nodes_from(vertices)
    G.add_edges_from(edges)
    
    # Пробуем DFS от разных вершин
    for start_node in vertices:
        tree = list(nx.dfs_tree(G, source=start_node).edges())
        if len(tree) == len(vertices) - 1 and not is_chain(vertices, tree):
            return tree, f"DFS от вершины {start_node}"
            
    # Пробуем BFS от разных вершин
    for start_node in vertices:
        tree = list(nx.bfs_tree(G, source=start_node).edges())
        if len(tree) == len(vertices) - 1 and not is_chain(vertices, tree):
            return tree, f"BFS от вершины {start_node}"
            
    # Если ничего не вышло, возвращаем DFS по умолчанию
    return list(nx.dfs_tree(G, source=vertices[0]).edges()), "DFS (по умолчанию, возможно это цепь)"

# ============================================================
# 6. РИСОВАНИЕ
# ============================================================
def draw_graph(vertices, edges, pos, title, edge_color='gray', highlight_edges=None, filename=None):
    G = nx.Graph()
    G.add_nodes_from(vertices)
    G.add_edges_from(edges)

    plt.figure(figsize=(7, 6))
    nx.draw_networkx_nodes(G, pos, node_size=800, node_color='lightblue', edgecolors='black')
    nx.draw_networkx_labels(G, pos, font_size=14, font_weight='bold')
    nx.draw_networkx_edges(G, pos, width=1.5, edge_color=edge_color)

    if highlight_edges:
        H = nx.Graph()
        H.add_nodes_from(vertices)
        H.add_edges_from(highlight_edges)
        nx.draw_networkx_edges(H, pos, width=3, edge_color='red', style='solid')

    plt.title(title, fontsize=14)
    plt.axis('off')
    plt.tight_layout()
    if filename:
        plt.savefig(filename, dpi=150)
    plt.show()

# ============================================================
# 7. ОСНОВНОЙ СЦЕНАРИЙ
# ============================================================
def main():
    print("Доступные графы для выбора:")
    for k, g in GRAPHS.items():
        print(f"  {k}) {g['name']}")

    choice = input("\nВведите букву выбранного преподавателем графа (а, б, в, г): ").strip().lower()
    
    if choice not in GRAPHS:
        print("Ошибка: неверный выбор графа.")
        return
        
    graph = GRAPHS[choice]
    edges = graph["edges"]
    pos = graph["pos"]

    # Собираем вершины из ребер
    vertices = sorted(list({v for e in edges for v in e}))
    
    # Очистка от дубликатов ребер (если случайно задвоились при вводе)
    # В алгоритме Эйлера кратные ребра важны, но на рисунках они могут быть простыми.
    # Для матрицы смежности оставляем как есть (если мультиграф).
    # Но для nx.Graph (рисование) лучше убрать дубликаты, чтобы не было ошибок.
    simple_edges = list(set(tuple(sorted(e)) for e in edges))

    M, idx = build_adj_matrix(vertices, edges)

    print(f"\nВыбран граф: {graph['name']}")
    print(f"Вершины: {vertices}")
    print_matrix(vertices, M)

    # --- Проверка Эйлера ---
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
        vertices, simple_edges, pos,
        title=f"Граф {choice}) {graph['name']}",
        filename=f"graph_{choice}.png"
    )

    # --- Поиск остова (не цепи) ---
    print("\n=== Построение остова (отличного от цепи) ===")
    tree, method = get_non_chain_tree(vertices, simple_edges)
    
    print(f"Метод: {method}")
    print("Рёбра остова:", tree)

    if is_chain(vertices, tree):
        print("Внимание: полученный остов является цепью (в силу структуры графа).")
    else:
        print("Остов не является цепью — условие выполнено.")

    # --- Рисунок остова ---
    draw_graph(
        vertices, simple_edges, pos,
        title=f"Остов графа {choice})",
        edge_color='lightgray',
        highlight_edges=tree,
        filename=f"spanning_tree_{choice}.png"
    )

    print("\nГотово. Рисунки сохранены.")

if __name__ == "__main__":
    main()