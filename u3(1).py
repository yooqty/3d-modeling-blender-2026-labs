import itertools
import networkx as nx
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


# ---------- Задание 2: признак Хватала (Хватал–Эрдёш) ----------
def chvatal_erdos(alpha: int, kappa: int) -> bool:
    """Если вершинная связность >= числа независимости (характеристического
    числа), то граф гамильтонов. Обратное неверно."""
    return kappa >= alpha


def report(alpha: int, kappa: int) -> str:
    if chvatal_erdos(alpha, kappa):
        return "κ(G) >= α(G): цикл Гамильтона СУЩЕСТВУЕТ"
    return "κ(G) < α(G): признак не выполнен, вывод сделать нельзя"


# ---------- Вспомогательные функции ----------
def independence_number(G):
    """α(G) = размер максимальной клики в дополнении графа."""
    return max(len(c) for c in nx.find_cliques(nx.complement(G)))


def has_hamiltonian_cycle(G):
    """Точная проверка перебором (для проверки результата признака)."""
    nodes = list(G.nodes)
    start = nodes[0]
    n = len(nodes)

    def dfs(v, visited):
        if len(visited) == n:
            return G.has_edge(v, start)
        for u in G[v]:
            if u not in visited:
                visited.add(u)
                if dfs(u, visited):
                    return True
                visited.remove(u)
        return False

    return dfs(start, {start})


# ---------- Графы с рисунка ----------
def graph_a():
    """а) Граф Гольднера–Харари: 11 вершин, 27 рёбер.
    Берём треугольную бипирамиду и в каждую из 6 граней добавляем вершину."""
    G = nx.Graph()
    top, bottom = "T", "B"
    eq = ["x", "y", "z"]
    G.add_edges_from(itertools.combinations(eq, 2))
    for e in eq:
        G.add_edge(top, e)
        G.add_edge(bottom, e)
    faces = []
    for apex in (top, bottom):
        for e1, e2 in itertools.combinations(eq, 2):
            faces.append((apex, e1, e2))
    for i, f in enumerate(faces):
        for v in f:
            G.add_edge(f"f{i}", v)
    return G


def graph_b():
    """б) Граф Петерсена: 10 вершин, 15 рёбер."""
    return nx.petersen_graph()


def analyse(G, name, pos):
    n, m = G.number_of_nodes(), G.number_of_edges()
    alpha = independence_number(G)
    kappa = nx.node_connectivity(G)
    ham = has_hamiltonian_cycle(G)
    print(f"--- Граф {name}: n={n}, m={m} ---")
    print(f"α(G) = {alpha}, κ(G) = {kappa}")
    print("Признак Хватала:", report(alpha, kappa))
    print("Проверка перебором:",
          "цикл Гамильтона есть" if ham else "цикла Гамильтона НЕТ")
    print()
    return alpha, kappa, ham


def draw(G, name, alpha, kappa, ham, pos, fname):
    plt.figure(figsize=(6, 6))
    nx.draw(G, pos, with_labels=False, node_size=120,
            node_color="red", edge_color="tab:blue")
    verdict = "гамильтонов" if ham else "не гамильтонов"
    plt.title(f"{name}: α={alpha}, κ={kappa}, {verdict}")
    plt.savefig(fname, dpi=150, bbox_inches="tight")
    plt.close()


if __name__ == "__main__":
    Ga, Gb = graph_a(), graph_b()
    pos_a = nx.planar_layout(Ga)
    pos_b = nx.shell_layout(Gb, nlist=[range(5, 10), range(0, 5)])

    for G, name, pos, f in [(Ga, "а)", pos_a, "graph_a.png"),
                            (Gb, "б)", pos_b, "graph_b.png")]:
        a, k, h = analyse(G, name, pos)
        draw(G, name, a, k, h, pos, f"/mnt/user-data/outputs/{f}")

    # Ввод вручную, как требует задание
    try:
        a = int(input("Введите α(G): "))
        k = int(input("Введите κ(G): "))
        print(report(a, k))
    except EOFError:
        pass