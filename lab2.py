import networkx as nx
import matplotlib.pyplot as plt


n = 30
p = 0.75


G = nx.erdos_renyi_graph(n, p)


degrees = dict(G.degree())


average_degree = sum(degrees.values()) / n


theoretical_degree = (n - 1) * p


print("Количество вершин:", n)
print("Вероятность появления ребра:", p)
print("Количество рёбер:", G.number_of_edges())
print("Средняя степень по программе:", average_degree)
print("Теоретическая средняя степень:", theoretical_degree)
