# ============================================================
# Алгоритм Флойда-Уоршелла — Задание 1
# Без ложного срабатывания "Negative-weight cycle found"
# ============================================================

def print_path(path, v, u, route):
    """Рекурсивно восстанавливает путь из v в u."""
    if path[v][u] == v:
        return
    print_path(path, v, path[v][u], route)
    route.append(path[v][u])


def print_solution(path, n):
    """Печатает кратчайшие пути между всеми парами вершин."""
    for v in range(n):
        for u in range(n):
            if u != v and path[v][u] != -1:
                route = [v]
                print_path(path, v, u, route)
                route.append(u)
                print(f"Кратчайший путь {v} -> {u}: {route}")


def floyd_warshall(adj_matrix):
    if not adj_matrix:
        return None

    n = len(adj_matrix)

    # ГЛУБОКАЯ копия — обязательно, иначе портим исходную матрицу
    cost = [row[:] for row in adj_matrix]

    # Матрица предшественников
    path = [[None] * n for _ in range(n)]
    for v in range(n):
        for u in range(n):
            if v == u:
                path[v][u] = 0
            elif cost[v][u] != float('inf'):
                path[v][u] = v
            else:
                path[v][u] = -1

    # Основной тройной цикл — БЕЗ проверки диагонали внутри
    for k in range(n):
        for v in range(n):
            for u in range(n):
                if (cost[v][k] != float('inf')
                        and cost[k][u] != float('inf')
                        and cost[v][k] + cost[k][u] < cost[v][u]):
                    cost[v][u] = cost[v][k] + cost[k][u]
                    path[v][u] = path[k][u]

    # Проверка отрицательного цикла — ТОЛЬКО ПОСЛЕ всех итераций
    for v in range(n):
        if cost[v][v] < 0:
            print("Negative-weight cycle found")
            return None

    # Вывод матрицы кратчайших расстояний
    print("Матрица кратчайших расстояний:")
    for row in cost:
        print(row)
    print()

    # Вывод путей
    print_solution(path, n)

    return cost


if __name__ == '__main__':
    # Матрица смежности из методички (Задание 1)
    adj_matrix = [
        [0,  1, -2,  1],
        [4,  0,  3,  1],
        [1,  1,  0,  2],
        [1, -1,  1,  0],
    ]

    floyd_warshall(adj_matrix)