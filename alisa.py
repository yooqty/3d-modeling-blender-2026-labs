I = float('inf')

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

def floydWarshall(adjMatrix):
    if not adjMatrix:
        return
    n = len(adjMatrix)
    cost = [row[:] for row in adjMatrix]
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
                   and cost[v][k] + cost[k][u] < cost[v][u]:
                    cost[v][u] = cost[v][k] + cost[k][u]
                    path[v][u] = path[k][u]
            if cost[v][v] < 0:
                print('Negative-weight cycle found')
                return

    # Вывод таблицы кратчайших путей
    print("Таблица кратчайших путей:")
    print("      " + "".join(f"{j:>6}" for j in range(n)))
    for i in range(n):
        row = f"{i:>4} |"
        for j in range(n):
            val = cost[i][j]
            row += f'{"INF":>6}' if val == float('inf') else f'{val:>6}'
        print(row)
    print()

    printSolution(path, n)

if name == 'main':
    I = float('inf')

    # Матрица смежности для графа:
    # 0 -> 1 (5), 1 -> 3 (3), 1 -> 2 (5),
    # 3 -> 2 (-5), 3 -> 0 (2), 2 -> 0 (-3)
    adjMatrix = [
        [ 0,  5,  I,  I],
        [ I,  0,  5,  3],
        [-3,  I,  0,  I],
        [ 2,  I, -5,  0],
    ]

    floydWarshall(adjMatrix)