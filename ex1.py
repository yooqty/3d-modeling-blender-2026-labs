import networkx as nx
import matplotlib.pyplot as plt

# Вершины
vertices = ['A', 'B', 'C', 'D', 'E', 'F']
n = len(vertices)

# Матрица весов (0 — нет ребра)
INF = 0
W = [[INF] * n for _ in range(n)]

def add_edge(u, v, w):
    i, j = vertices.index(u), vertices.index(v)
    W[i][j] = W[j][i] = w

edges = [
    ('A', 'B', 7),
    ('A', 'C', 4),
    ('B', 'E', 2),
    ('B', 'C', 4),
    ('C', 'D', 4),
    ('C', 'E', 8),
    ('E', 'D', 4),
    ('E', 'F', 5),
    ('D', 'F', 12),
]

for u, v, w in edges:
    add_edge(u, v, w)

print("Матрица весов графа:")
print("    " + " ".join(f"{v:>4}" for v in vertices))
for i, row in enumerate(W):
    print(f"{vertices[i]:>3} " + " ".join(f"{x:>4}" for x in row))

# ---------- Алгоритм Краскала ----------
class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx
        self.parent[ry] = rx
        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1
        return True


# Список рёбер (u, v, w)
edge_list = []
for i in range(n):
    for j in range(i + 1, n):
        if W[i][j] != 0:
            edge_list.append((W[i][j], i, j))

edge_list.sort()  # сортировка по весу

dsu = DSU(n)
mst_edges = []
total_weight = 0

for w, i, j in edge_list:
    if dsu.union(i, j):
        mst_edges.append((i, j, w))
        total_weight += w
        if len(mst_edges) == n - 1:
            break

# Матрица остова
MST = [[0] * n for _ in range(n)]
for i, j, w in mst_edges:
    MST[i][j] = MST[j][i] = w

print("\nМатрица остова минимального веса (алгоритм Краскала):")
print("    " + " ".join(f"{v:>4}" for v in vertices))
for i, row in enumerate(MST):
    print(f"{vertices[i]:>3} " + " ".join(f"{x:>4}" for x in row))

print(f"\nВес остова: {total_weight}")
print("Рёбра остова:")
for i, j, w in mst_edges:
    print(f"  {vertices[i]} - {vertices[j]} : {w}")

# ---------- Рисунок остова ----------
G = nx.Graph()
G.add_nodes_from(vertices)
for i, j, w in mst_edges:
    G.add_edge(vertices[i], vertices[j], weight=w)

# Позиции как на исходном рисунке
pos = {
    'A': (0, 1),
    'B': (1, 2),
    'C': (1, 0),
    'E': (2, 2),
    'D': (2, 0),
    'F': (3, 1),
}

plt.figure(figsize=(8, 6))
nx.draw_networkx_nodes(G, pos, node_size=1200, node_color='lightblue', edgecolors='black')
nx.draw_networkx_labels(G, pos, font_size=14, font_weight='bold')
nx.draw_networkx_edges(G, pos, width=2, edge_color='gray')
nx.draw_networkx_edge_labels(
    G, pos,
    edge_labels={(u, v): d['weight'] for u, v, d in G.edges(data=True)},
    font_size=12
)
plt.title(f"Остов минимального веса (Краскал), вес = {total_weight}")
plt.axis('off')
plt.tight_layout()
plt.savefig('kruskal_mst.png', dpi=150)
plt.show()