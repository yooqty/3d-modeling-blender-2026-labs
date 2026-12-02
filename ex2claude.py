import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque

# ---------- 1. Графы из задания (матрицы смежности) ----------
def matrix_from_edges(names, edges):
    idx = {v: i for i, v in enumerate(names)}
    M = np.zeros((len(names), len(names)), dtype=int)
    for u, v in edges.split():
        pass
    return M

def build(names, edge_list):
    idx = {v: i for i, v in enumerate(names)}
    M = np.zeros((len(names), len(names)), dtype=int)
    for u, v in edge_list:
        M[idx[u], idx[v]] = M[idx[v], idx[u]] = 1
    return M

def polar(r, deg):
    a = np.radians(deg)
    return (r * np.cos(a), r * np.sin(a))

GRAPHS = {}

# а) пятиугольник + пентаграмма (все степени = 4)
names_a = list("abcdefghij")
edges_a = [("a","b"),("b","e"),("e","j"),("j","i"),("i","a"),
           ("a","c"),("c","d"),("d","e"),
           ("b","c"),("c","f"),("f","i"),
           ("b","d"),("d","h"),("h","j"),
           ("a","f"),("f","g"),("g","j"),
           ("e","h"),("h","g"),("g","i")]
pos_a = {"b": polar(1, 90), "e": polar(1, 18), "j": polar(1, -54),
         "i": polar(1, -126), "a": polar(1, 162),
         "d": polar(.38, 54), "c": polar(.38, 126), "f": polar(.38, 198),
         "g": polar(.38, 270), "h": polar(.38, 342)}
GRAPHS["а"] = (names_a, build(names_a, edges_a), pos_a)

# б) центральная вершина f
names_b = list("abcdefgij")
edges_b = [("a","b"),("a","g"),("a","f"),
           ("c","b"),("c","d"),("c","f"),
           ("e","d"),("e","j"),("e","f"),
           ("i","g"),("i","j"),("i","f"),
           ("f","b"),("f","d"),("f","g"),("f","j")]
pos_b = {"f": (0, 0), "a": (-1, 0), "e": (1, 0), "c": (0, 1), "i": (0, -1),
         "b": (-.35, .35), "d": (.35, .35), "g": (-.35, -.35), "j": (.35, -.35)}
GRAPHS["б"] = (names_b, build(names_b, edges_b), pos_b)

# в) граф Петерсена
names_c = list("abcdefghij")
edges_c = [("a","b"),("b","c"),("c","d"),("d","e"),("e","a"),
           ("a","f"),("b","g"),("c","h"),("d","i"),("e","j"),
           ("f","h"),("h","j"),("j","g"),("g","i"),("i","f")]
pos_c = {"a": polar(1, 90), "b": polar(1, 18), "c": polar(1, -54),
         "d": polar(1, -126), "e": polar(1, 162),
         "f": polar(.45, 90), "g": polar(.45, 18), "h": polar(.45, -54),
         "i": polar(.45, -126), "j": polar(.45, 162)}
GRAPHS["в"] = (names_c, build(names_c, edges_c), pos_c)

# г)
names_d = list("abcde")
edges_d = [("a","b"),("b","c"),("a","d"),("d","c"),("a","e"),("c","e")]
pos_d = {"a": (0, 1), "b": (-1, 0), "c": (0, -1), "d": (.4, 0), "e": (1.5, 0)}
GRAPHS["г"] = (names_d, build(names_d, edges_d), pos_d)

LATIN = {"a": "а", "b": "б", "v": "в", "g": "г"}   # на случай латинской раскладки


# ---------- 2. Алгоритмы (только по матрице смежности) ----------
def euler_cycle(M):
    """Алгоритм Хирхольцера. Возвращает список индексов вершин или None."""
    n = len(M)
    deg = M.sum(axis=1)
    m = int(deg.sum() // 2)
    if m == 0 or any(d % 2 for d in deg):
        return None
    A = M.copy()
    start = int(np.nonzero(deg)[0][0])
    stack, cycle = [start], []
    while stack:
        v = stack[-1]
        nxt = np.nonzero(A[v])[0]
        if len(nxt):
            u = int(nxt[0])
            A[v, u] = A[u, v] = 0
            stack.append(u)
        else:
            cycle.append(stack.pop())
    if len(cycle) - 1 != m:          # не все рёбра пройдены -> граф несвязен
        return None
    return cycle[::-1]


def spanning_tree(M):
    """Остов поиском в ширину из вершины максимальной степени.
    Корень имеет степень >= 3, поэтому остов не является цепью."""
    n = len(M)
    root = int(np.argmax(M.sum(axis=1)))
    seen, edges = {root}, []
    q = deque([root])
    while q:
        v = q.popleft()
        for u in np.nonzero(M[v])[0]:
            u = int(u)
            if u not in seen:
                seen.add(u)
                edges.append((v, u))
                q.append(u)
    return edges


# ---------- 3. Ввод / вывод ----------
def main():
    print("Графы: а, б, в, г")
    key = input("Укажите выбранный преподавателем граф: ").strip().lower()
    key = LATIN.get(key, key)
    if key not in GRAPHS:
        print("Такого графа нет")
        return

    names, M, pos = GRAPHS[key]
    print(f"\nМатрица смежности графа {key}):")
    print("   " + " ".join(names))
    for nm, row in zip(names, M):
        print(f"{nm}  " + " ".join(map(str, row)))

    cyc = euler_cycle(M)
    if cyc:
        print("\nЭйлеров цикл:", " -> ".join(names[i] for i in cyc))
    else:
        print("\nЭйлеров цикл отсутствует")

    tree = spanning_tree(M)
    print("Рёбра остова:", ", ".join(f"{names[u]}-{names[v]}" for u, v in tree))

    # рисунок
    G = nx.from_numpy_array(M)
    G = nx.relabel_nodes(G, {i: n for i, n in enumerate(names)})
    T = nx.Graph([(names[u], names[v]) for u, v in tree])

    fig, axes = plt.subplots(1, 2, figsize=(11, 5))
    nx.draw(G, pos, ax=axes[0], with_labels=True, node_color="lightblue",
            node_size=600)
    axes[0].set_title(f"Граф {key})")
    nx.draw(G, pos, ax=axes[1], with_labels=True, node_color="lightblue",
            node_size=600, edge_color="lightgray", style="dashed")
    nx.draw_networkx_edges(T, pos, ax=axes[1], edge_color="red", width=2.5)
    axes[1].set_title(f"Остов графа {key}) (красным)")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()