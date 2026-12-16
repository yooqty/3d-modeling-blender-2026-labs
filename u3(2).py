import matplotlib.pyplot as plt
import networkx as nx


def task3_graphs():
  graphs = [
      ("а) Граф икосаэдра", nx.icosahedral_graph(), "salmon"),
      ("б) Граф Петерсена", nx.petersen_graph(), "lightblue"),
  ]

  fig, axes = plt.subplots(1, 2, figsize=(11, 5))

  for i, (name, G, color) in enumerate(graphs):
    print(f"=== {name} ===")
    alpha = int(input("Введите характеристическое число alpha(G): "))
    kappa = int(input("Введите вершинную связность kappa(G): "))

    if kappa >= alpha:
      status = "Гамильтонов цикл ЕСТЬ (выполнен признак Хватала — Эрдёша)"
    else:
      status = "Признак НЕ выполнен (гамильтонов цикл не гарантирован / отсутствует)"

    print(f"Результат: {status}\n")

    # Отрисовка графа
    if i == 0:
      nx.draw_spring(
          G, ax=axes[i], with_labels=True, node_color=color, node_size=500
      )
    else:
      nx.draw_shell(
          G,
          nlist=[range(5, 10), range(5)],
          ax=axes[i],
          with_labels=True,
          node_color=color,
          node_size=500,
      )
    axes[i].set_title(f"{name}\n(alpha={alpha}, kappa={kappa})")

  plt.tight_layout()
  plt.show()


task3_graphs()