from math import comb, factorial

def count_cycles_with_leaf(n):
    """
    Считает количество простых циклов с листом в полном графе K_n.
    """
    if n < 4:
        return 0  # минимальный цикл — треугольник (3) + лист (1) = 4 вершины
    
    total = 0
    details = []  # для вывода расчёта
    for k in range(3, n):  # k — длина цикла (от 3 до n-1)
        ways_choose_cycle_verts = comb(n, k)
        ways_cycle = factorial(k - 1) // 2  # количество простых циклов на k вершинах
        ways_choose_leaf = (n - k)
        ways_attach_leaf = k
        
        term = ways_choose_cycle_verts * ways_cycle * ways_choose_leaf * ways_attach_leaf
        total += term
        
        details.append((k, ways_choose_cycle_verts, ways_cycle, ways_choose_leaf, ways_attach_leaf, term))
    
    return total, details


def print_calculation(n):
    print(f"\n=== Расчёт для n = {n} ===")
    if n < 4:
        print("Для n < 4 циклов с листом нет.")
        return
    
    total, details = count_cycles_with_leaf(n)
    
    print(f"{'k (длина цикла)':<15} | {'C(n,k)':<8} | {'Циклов на k':<12} | {'Листьев':<8} | {'Куда крепим':<12} | {'Итого':<8}")
    print("-" * 80)
    for k, c1, c2, c3, c4, term in details:
        print(f"{k:<15} | {c1:<8} | {c2:<12} | {c3:<8} | {c4:<12} | {term:<8}")
    print("-" * 80)
    print(f"Всего простых циклов с листом в K_{n}: {total}")


if __name__ == "__main__":
    # 1) Ввод n
    n = int(input("Введите количество вершин полного графа n (n >= 4): "))
    
    # 2) Вывод количества
    total, _ = count_cycles_with_leaf(n)
    print(f"\nКоличество простых циклов с листом в полном графе K_{n}: {total}")
    
    # 3) Показ расчёта для n = 4
    print_calculation(4)