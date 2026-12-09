def printPath(path, v, u, route):
    if path[v][u] == v:
        return
    printPath(path, v, path[v][u], route)
    route.append(path[v][u])


def printSolution(path, n):
    for v in range(n):
        for u in range(n):
            if u != v and path[v][u] != -1:
                route = [v]
                printPath(path, v, u, route)
                route.append(u)
                print(f'The shortest path from {v} —> {u} is', route)


def printCost(cost, n):
    print('\nТаблица кратчайших расстояний:')
    print('     ' + ''.join(f'{j:>5}' for j in range(n)))
    for i in range(n):
        print(f'{i:>3}  ' + ''.join(f'{cost[i][j]:>5}' for j in range(n)))


def floydWarshall(adjMatrix):
    if not adjMatrix:
        return
    n = len(adjMatrix)
    cost = [row[:] for row in adjMatrix]   # глубокая копия
    path = [[None for _ in range(n)] for _ in range(n)]

    for v in range(n):
        for u in range(n):
            if v == u:
                path[v][u] = 0
            elif cost[v][u] != float('inf'):
                path[v][u] = v
            else:
                path[v][u] = -1

    for k in range(n):
        for v in range(n):
            for u in range(n):
                if cost[v][k] != float('inf') and cost[k][u] != float('inf') \
                        and (cost[v][k] + cost[k][u] < cost[v][u]):
                    cost[v][u] = cost[v][k] + cost[k][u]
                    path[v][u] = path[k][u]

    # Проверка отрицательного цикла — ПОСЛЕ всех итераций!
    for v in range(n):
        if cost[v][v] < 0:
            print('Negative-weight cycle found')
            return

    printSolution(path, n)
    printCost(cost, n)


if __name__ == '__main__':
    I = float('inf')
    # Матрица из методички (Задание 1)
    adjMatrix = [
        [0, 1, -2, 1],
        [4, 0, 3, 1],
        [1, 1, 0, 2],
        [1, -1, 1, 0],
    ]
    floydWarshall(adjMatrix)