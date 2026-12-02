import networkx as nx
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, minimize
import random



G = nx.Graph()

"""
G.add_nodes_from([1, 2, 3, 4])
G.add_edges_from([(1, 2), (1, 3), (2, 4), (3, 4), (2, 3)])
"""

"""
G.add_nodes_from([1, 2, 3])
G.add_edges_from([(1, 2), (1, 3), (2, 3)])
"""

"""
G.add_nodes_from([1, 2, 3, 4, 5])
G.add_edges_from([(1, 2), (1, 3), (2, 3), (3, 4), (3, 5), (4, 5)])
"""

#G.add_nodes_from([1, 2, 3, 4, 5, 6, 7])
#G.add_edges_from([(2, 3), (3, 4), (3, 5), (4, 5), (2, 6), (2, 7), (6, 7), (1, 5), (1, 6)])


#G.add_nodes_from([1, 2, 3, 4, 5, 6, 7, 8, 9])
#G.add_edges_from([(1, 2), (2, 3), (2, 4), (4, 5), (3, 5),
#                  (5, 6), (6, 7), (7, 8), (8, 9), (1, 9), (4, 8)])

G = nx.karate_club_graph()
# https://networkx.org/documentation/stable/auto_examples/algorithms/plot_girvan_newman.html


"""
from analyze_graph import load_graph
G, _ = load_graph("dolphins.gml")
#G, _ = load_graph("Krackhardt-High-Tech_multiplex.edges")
#G, _ = load_graph("Cohen/small_final/cohen_frazzini_mini.edges")
print(G.nodes())
print(len(G.nodes), len(G.edges))
"""


#G = nx.florentine_families_graph()
#print(G.nodes)

#G = nx.dorogovtsev_goltsev_mendes_graph(4)

"""
# пример из статьи: Li et al. Efficient algorithms for finding diversified
# top-k structural hole spanners in social networks (2022)
G.add_nodes_from([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30])
G.add_edges_from([(1, 11), (1, 10), (1, 5), (1, 6),
                  (2, 5), (2, 6), (2, 7),
                  (3, 8), (3, 27), (3, 28),
                  (4, 9), (4, 27), (4, 13),
                  (5, 16), (5, 17), (5, 18),
                  (6, 19), (6, 20), (6, 21),
                  (7, 9), (7, 23), (7, 8), (7, 24),
                  (8, 23), (8, 24),
                  (9, 24),
                  (10, 14), (10, 15), (10, 11),
                  (11, 12), (11, 15),
                  (12, 14),
                  (13, 25), (13, 26),
                  (14, 15),
                  (16, 17),
                  (19, 21),
                  (20, 22),
                  (21, 22),
                  (23, 24),
                  (25, 26),
                  (27, 28), (27, 29), (27, 30),
                  (28, 29), (28, 30),
                  (29, 30)])
"""

"""
G.add_nodes_from(list(range(1, 37)))
G.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 5), (5, 6),
                  (1, 7), (2, 8), (3, 9), (4, 10), (5, 11), (6, 12),
                  (7, 8), (8, 9), (9, 10), (10, 11), (11, 12),
                  (7, 13), (8, 14), (9, 15), (10, 16), (11, 17), (12, 18),
                  (13, 14), (14, 15), (15, 16), (16, 17), (17, 18),
                  (13, 19), (14, 20), (15, 21), (16, 22), (17, 23), (18, 24),
                  (19, 20), (20, 21), (21, 22), (22, 23), (23, 24),
                  (19, 25), (20, 26), (21, 27), (22, 28), (23, 29), (24, 30),
                  (25, 26), (26, 27), (27, 28), (28, 29), (29, 30),
                  (25, 31), (26, 32), (27, 33), (28, 34), (29, 35), (30, 36),
                  (31, 32), (32, 33), (33, 34), (34, 35), (35, 36)])
"""

"""
G.add_nodes_from(list(range(1, 37)))
G.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 5), (5, 6),
                  (1, 7), (2, 8), (3, 9), (4, 10), (5, 11), (6, 12),
                  (7, 8), (8, 9), (9, 10), (10, 11), (11, 12),
                  (7, 13), (8, 14), (9, 15), (10, 16), (11, 17), (12, 18),
                  (13, 14), (14, 15), (15, 16), (16, 17), (17, 18),
                  (13, 19), (14, 20), (15, 21), (16, 22), (17, 23), (18, 24),
                  (19, 20), (20, 21), (21, 22), (22, 23), (23, 24),
                  (19, 25), (20, 26), (21, 27), (22, 28), (23, 29), (24, 30),
                  (25, 26), (26, 27), (27, 28), (28, 29), (29, 30),
                  (25, 31), (26, 32), (27, 33), (28, 34), (29, 35), (30, 36),
                  (31, 32), (32, 33), (33, 34), (34, 35), (35, 36),
                  (2, 7), (3, 8), (4, 9), (5, 10), (6, 11),
                  (8, 13), (9, 14), (10, 15), (11, 16), (12, 17),
                  (14, 19), (15, 20), (16, 21), (17, 22), (18, 23),
                  (20, 25), (21, 26), (22, 27), (23, 28), (24, 29),
                  (26, 31), (27, 32), (28, 33), (29, 34), (30, 35)])
"""

"""
G.add_nodes_from(list(range(1, 46)))
G.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 5), (5, 6),
                  (1, 7), (2, 8), (3, 9), (4, 10), (5, 11), (6, 12),
                  (7, 8), (8, 9), (9, 10), (10, 11), (11, 12),
                  (7, 13), (8, 14), (9, 15), (10, 16), (11, 17), (12, 18),
                  (13, 14), (14, 15), (15, 16), (16, 17), (17, 18),
                  (13, 19), (14, 20), (15, 21), (16, 22), (17, 23), (18, 24),
                  (19, 20), (20, 21), (21, 22), (22, 23), (23, 24),
                  (19, 25), (20, 26), (21, 27), (22, 28), (23, 29), (24, 30),
                  (25, 26), (26, 27), (27, 28), (28, 29), (29, 30),
                  (25, 31), (26, 32), (27, 33), (28, 34), (29, 35), (30, 36),
                  (31, 32), (32, 33), (33, 34), (34, 35), (35, 36),

                  (36, 37), (37, 38), (38, 39), (37, 40), (38, 41), (39, 42),
                  (40, 41), (41, 42), (40, 43), (41, 44), (42, 45),
                  (43, 44), (44, 45)])
"""

"""
G.add_nodes_from(list(range(1, 46)))
G.add_edges_from([(1, 2), (2, 3), (3, 4), (4, 5), (5, 6),
                  (1, 7), (2, 8), (3, 9), (4, 10), (5, 11), (6, 12),
                  (7, 8), (8, 9), (9, 10), (10, 11), (11, 12),
                  (7, 13), (8, 14), (9, 15), (10, 16), (11, 17), (12, 18),
                  (13, 14), (14, 15), (15, 16), (16, 17), (17, 18),
                  (13, 19), (14, 20), (15, 21), (16, 22), (17, 23), (18, 24),
                  (19, 20), (20, 21), (21, 22), (22, 23), (23, 24),
                  (19, 25), (20, 26), (21, 27), (22, 28), (23, 29), (24, 30),
                  (25, 26), (26, 27), (27, 28), (28, 29), (29, 30),
                  (25, 31), (26, 32), (27, 33), (28, 34), (29, 35), (30, 36),
                  (31, 32), (32, 33), (33, 34), (34, 35), (35, 36),

                  (12, 37), (37, 38), (38, 39), (37, 40), (38, 41), (39, 42),
                  (18, 40), (40, 41), (41, 42), (40, 43), (41, 44), (42, 45),
                  (24, 43), (43, 44), (44, 45)])
"""

#G = nx.krackhardt_kite_graph()

"""
G.add_nodes_from(['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o'])
G.add_edges_from([('a', 'd'), ('b', 'd'), ('b', 'e'), ('c', 'e'), ('d', 'e'), ('d', 'f'),
                  ('e', 'g'), ('f', 'h'), ('g', 'h'), ('h', 'i'),
                  ('i', 'j'), ('i', 'k'), ('i', 'l'), ('j', 'k'),
                  ('l', 'm'), ('l', 'n'), ('l', 'o')])
"""

#G = nx.grid_graph(dim=(20, 20))

#source = 'Beak' #'Medici'  # 'a'
source = 1



def get_initial_alphas(graph, start):
    """
    Вход: graph - орграф
          start - начальная вершина
    Выход: alpha - начальное приближение для коэффициентов
             (распределение поровну по рёбрам, входящим в каждую вершину)
           beta - матрица коэффициентов шумов:
             beta[v, e] - это коэффициент сигнала, пришедшего в вершину v, при шуме на ребре e
    """
    num_alphas = len(graph.edges())
    alpha = np.zeros(num_alphas)
    for u in graph.nodes():
        num_incoming = graph.in_degree(u)
        for v, _, data in graph.in_edges(u, data=True):
            # v - вершина, из которой идёт ребро в u
            ind = data['num']  # индекс ребра (v, u)
            alpha[ind] = 1. / num_incoming
    # пока заглушка - нулевая матрица beta
    beta = np.zeros((len(graph.nodes()), len(graph.edges())))
    #beta = np.ones((len(graph.nodes()), len(graph.edges())))
    beta[graph.nodes[start]['vert_num'], :] = np.zeros(len(graph.edges()))
    for v, _, data in graph.in_edges(start, data=True):
        alpha[data['num']] = 0.0
    return alpha, beta


def improve_alphas(graph, start, cur_alpha, cur_beta):
    """
    Вход: graph - орграф
          start - вершина-источник сигнала
          cur_alpha - коэффициенты на всех ребрах
          cur_beta - матрица шумовых коэффициентов (на всех ребрах) в каждой вершине
    Выход: new_alpha - улучшенные коэффициенты на всех рёбрах
           new_beta - улучшенная матрица шумовых коэффициентов
    """
    new_alpha = cur_alpha.copy()
    new_beta = cur_beta.copy()
    nodes_list = list(graph.nodes())
    random.shuffle(nodes_list)
    for v in nodes_list:
        if v == start:
            continue

        # оптимизируем коэффициенты при сигналах, пришедших в вершину v ...
        num_alphas = graph.in_degree(v)

        def calc_beta(alpha_v):
            beta_v = np.zeros(len(graph.edges()))
            for i, (u, _, data) in enumerate(graph.in_edges(v, data=True)):
                beta_v += alpha_v[i] * new_beta[graph.nodes[u]['vert_num'], :]
                beta_v[data['num']] += alpha_v[i] * 1.0  # единичная дисперсия всех шумов
            return beta_v

        def calc_variance(alpha_v):
            beta_v = calc_beta(alpha_v)
            return sum(beta_v ** 2)

        # TODO: добавить gamma - вектор коэффициентов при дополнительных шумах в вершинах графа
        # TODO: сделать дисперсии на ребрах не только единичными (чтобы они задавались)

        alpha_v = np.array([new_alpha[graph.edges[u, v]['num']] for u, _ in graph.in_edges(v)])
        # оптимизируем alpha_v
        bounds = Bounds([0] * len(alpha_v), [1] * len(alpha_v))
        A = np.ones((1, len(alpha_v)))
        rhs = np.ones(1)
        linear_constraint = LinearConstraint(A, rhs, rhs)
        res = minimize(calc_variance, alpha_v, method='SLSQP', # method='trust-constr',
                       constraints=linear_constraint)  #, bounds=bounds)  #, options={'verbose': 1})
        alpha_v = res.x
        for i, (u, _) in enumerate(graph.in_edges(v)):
            new_alpha[graph.edges[u, v]['num']] = alpha_v[i]
        new_beta[graph.nodes[v]['vert_num'], :] = calc_beta(alpha_v)
        # TODO: сразу же обновить beta во всех других вершинах (кроме start)?

    return new_alpha, new_beta


def improve_alphas_oversimplified(graph, start, cur_alpha, cur_disp):
    """
    Вход: graph - орграф
          start - вершина-источник сигнала
          cur_alpha - коэффициенты на всех ребрах
          cur_disp - дисперсии в каждой вершине
    Выход: new_alpha - улучшенные коэффициенты на всех рёбрах
           new_disp - улучшенные дисперсии во всех вершинах
    """
    new_alpha = cur_alpha.copy()
    new_disp = cur_disp.copy()
    nodes_list = list(graph.nodes())
    random.shuffle(nodes_list)

    for v in nodes_list:
        if v == start:
            continue

        # оптимизируем коэффициенты при сигналах, пришедших в вершину v ...
        num_alphas = graph.in_degree(v)

        def calc_disp(alpha_v):
            disp_v = 0.0
            for i, (u, _, data) in enumerate(graph.in_edges(v, data=True)):
                disp_v += alpha_v[i] ** 2 * new_disp[graph.nodes[u]['vert_num']]
                disp_v += alpha_v[i] ** 2 * 1.0  # единичная дисперсия всех шумов
            return disp_v

        alpha_v = np.array([new_alpha[graph.edges[u, v]['num']] for u, _ in graph.in_edges(v)])
        # оптимизируем alpha_v
        bounds = Bounds([0] * len(alpha_v), [1] * len(alpha_v))
        A = np.ones((1, len(alpha_v)))
        rhs = np.ones(1)
        linear_constraint = LinearConstraint(A, rhs, rhs)
        res = minimize(calc_disp, alpha_v, method='SLSQP', #method='trust-constr',
                       constraints=linear_constraint)  #, bounds=bounds)  #, options={'verbose': 1})
        alpha_v = res.x
        for i, (u, _) in enumerate(graph.in_edges(v)):
            new_alpha[graph.edges[u, v]['num']] = alpha_v[i]
        new_disp[graph.nodes[v]['vert_num']] = calc_disp(alpha_v)
        # TODO: сразу же обновить beta во всех других вершинах (кроме start)?

    return new_alpha, new_disp



# создать такой же орграф
digraph = G.to_directed()

# добавить служебную информацию к рёбрам графа
# нумерация ребер графа
# (у двух симметричных ребер разные номера num)
edges_list = []
for i, e in enumerate(digraph.edges):
    digraph.edges[e]['num'] = i
    edges_list.append(e)
for i, v in enumerate(digraph.nodes):
    digraph.nodes[v]['vert_num'] = i

alpha0, beta0 = get_initial_alphas(digraph, source)
print(digraph.edges())
print(alpha0)
print(beta0)
alpha = alpha0.copy()
beta = beta0.copy()

num_steps = 100 #100

print("Обычная модель...")
for step in range(num_steps):
    print(f"Шаг {step + 1}")
    alpha, beta = improve_alphas(digraph, source, alpha, beta)
    print("alpha = ", alpha)
    #print("beta = ", beta)
    print("variance = ", np.sum(beta ** 2, axis=1))
print("\nОтвет:")
print(digraph.edges())
print("alpha = ", alpha)
#print("beta = ", beta)
print("variance = ", np.sum(beta ** 2, axis=1))
# TODO: вычислить расстояние между предыдущим и следующим приближениями

for i in range(len(digraph.edges())):
    print(list(digraph.edges())[i], '->', alpha[i])

for i, v in enumerate(digraph.nodes):
    print(f"beta[{v}] = {beta[i, :]}")

"""
potentials = np.zeros(len(digraph.nodes))
source_ind = digraph.nodes[source]['vert_num']
potentials[source_ind] = 1.0
for _, v, data in digraph.out_edges(source, data=True):
    print('test')
    edge_ind = data['num']  # индекс ребра (source, v)
    v_ind = digraph.nodes[v]['vert_num']
    potentials[v_ind] = potentials[source_ind] - beta[v_ind][edge_ind]
print(potentials)
"""

def calc_potentials(digraph, source, beta):
    potentials = np.zeros(len(digraph.nodes))
    #source_ind = digraph.nodes[source]['vert_num']
    #potentials[source_ind] = 1.0
    for u, v in nx.bfs_edges(digraph, source):
        edge_ind = digraph.edges[u, v]['num']  # индекс ребра (u, v)
        edge2_ind = digraph.edges[v, u]['num']  # индекс ребра (v, u)
        u_ind = digraph.nodes[u]['vert_num']
        v_ind = digraph.nodes[v]['vert_num']
        potentials[v_ind] = potentials[u_ind] + beta[v_ind][edge_ind] - beta[u_ind][edge2_ind]
    print("Рассчитанные потенциалы:", potentials)
    sum_currents_sources = 0
    for u in digraph.nodes():
        u_ind = digraph.nodes[u]['vert_num']
        sum_currents = 0.0
        sum_out_currents = 0.0
        sum_in_currents = 0.0
        for _, v in digraph.out_edges(u):
            v_ind = digraph.nodes[v]['vert_num']
            sum_currents += potentials[v_ind] - potentials[u_ind]
            edge_ind = digraph.edges[u, v]['num']  # индекс ребра (u, v)
            edge2_ind = digraph.edges[v, u]['num']  # индекс ребра (v, u)
            #sum_currents += beta[v_ind][edge_ind] - beta[u_ind][edge2_ind]
            sum_out_currents += beta[v_ind][edge_ind]
            sum_in_currents += beta[u_ind][edge2_ind]
            print(f"   ребро {u}, {v} -> beta[{v}][{u}, {v}] = {beta[v_ind][edge_ind]}; beta[{u}][{v}, {u}] = {beta[u_ind][edge2_ind]}")
            print(f"      ребро {u}, {v} -> alpha[({u}, {v})] = {alpha[edge_ind]}")
            print(f"      ребро {v}, {u} -> alpha[({v}, {u})] = {alpha[edge2_ind]}")
        print(f"Вершина {u}: сумма токов равна {sum_currents}; входящие {sum_in_currents}, исходящие {sum_out_currents}")
        for _, v in digraph.out_edges(u):
            edge2_ind = digraph.edges[v, u]['num']
            print(f"   проверка (св-во 1?): {alpha[edge2_ind]} == {beta[u_ind][edge2_ind] / sum_in_currents}")
        sum_currents_sources += sum_currents
    print("Сумма правых частей =", sum_currents_sources)
    """
    for u, v in digraph.edges():
        edge_ind = digraph.edges[u, v]['num']
        edge2_ind = digraph.edges[v, u]['num']
        u_ind = digraph.nodes[u]['vert_num']
        v_ind = digraph.nodes[v]['vert_num']
        print(u, v, ' -> ', potentials[v_ind] - potentials[u_ind], beta[v_ind][edge_ind] - beta[u_ind][edge2_ind])
    """
    # TODO: рассчитать alpha!
    return potentials

potentials = calc_potentials(digraph, source, beta)

alpha_hat = np.zeros(len(digraph.edges()))
for v in digraph.nodes():
    v_ind = digraph.nodes[v]['vert_num']
    currents = []
    for u, _ in digraph.in_edges(v):
        u_ind = digraph.nodes[u]['vert_num']
        #edge_ind = digraph.edges[u, v]['num']
        #edge2_ind = digraph.edges[v, u]['num']
        current = potentials[v_ind] - potentials[u_ind]
        if current > 0:
            currents.append((current, u))
    sum_currents = sum([c for c, _ in currents])
    if sum_currents > 0:
        for c, u in currents:
            u_ind = digraph.nodes[u]['vert_num']
            edge_ind = digraph.edges[u, v]['num']
            #edge2_ind = digraph.edges[v, u]['num']
            alpha_hat[edge_ind] = c / sum_currents
            print(f"ребро ({u}, {v}) -> alpha = {alpha_hat[edge_ind]}")

# TODO: запустить модель I с рассчитанными коэффициентами alpha
# сравнить - получатся ли такие же дисперсии?

orientation = nx.DiGraph()
for u, v, data in digraph.edges(data=True):
    u_ind = digraph.nodes[u]['vert_num']
    v_ind = digraph.nodes[v]['vert_num']
    if potentials[u_ind] < potentials[v_ind]:
        orientation.add_edge(u, v, num=data['num'])

"""
# Регуляризованный лапласиан...
mu = 0.05  # параметр регуляризации
nodes = list(G.nodes())
L = nx.laplacian_matrix(G).toarray().astype(float)  # матрица Лапласа
L += mu * np.diag(np.ones(len(nodes)))
print("матрица", L)
idx = {n: i for i, n in enumerate(nodes)}
# граничные условия
b = np.ones(len(nodes)) * mu  #np.zeros(len(nodes))
for node, val in [(source, 0.0)]:
    i = idx[node]
    L[i] = 0
    L[i][i] = 1
    b[i] = val
U = np.linalg.solve(L, b)
numbering = {n: -U[idx[n]] for n in nodes}
print("Узлы:", nodes)
print("Потенциалы узлов:", (1 - U))
print("Рассчитанные потенциалы:", U)
for u in G.nodes():
    #u_ind = G.nodes[u]['vert_num']
    u_ind = nodes.index(u)
    sum_currents = 0
    for _, v, data in G.edges(u, data=True):
        #v_ind = G.nodes[v]['vert_num']
        v_ind = nodes.index(v)
        sum_currents += U[v_ind] - U[u_ind]
    print(f"Вершина {u}: сумма токов равна {sum_currents}")
"""

def calc_variance(orientation, alpha, start):
    """
    Вход: orientation - орграф (ориентировка)
          alpha - вектор коэффициентов (на всех рёбрах)
          start - начальная вершина
          finish - конечная вершина
    Выход: variance - вектор дисперсий сигнала во всех вершинах
    """

    # определить порядок обработки вершин графа (топологическая сортировка)
    topsort = list(nx.topological_sort(orientation))

    # Посчитать коэффициенты при шумах на всех рёбрах...
    # словарь "вершина -> массив коэффициентов при шумах на всех рёбрах"
    #beta = {start: np.zeros(len(orientation.edges()))}
    beta = {start: np.zeros(len(digraph.edges()))}  # digraph - внешняя переменная!
    # для каждой вершины...
    for u in topsort:
        #beta[u] = np.zeros(len(orientation.edges()))
        beta[u] = np.zeros(len(digraph.edges()))  # digraph - внешняя переменная!
        # перебрать все входящие рёбра
        for v, _, data in orientation.in_edges(u, data=True):
            # v - вершина, из которой идёт ребро в u
            alpha_v = alpha[data['num']]  # коэффициент на ребре (v, u)
            # рассчитываем коэффициенты в вершине u
            beta[u] += alpha_v * beta[v]

            beta[u][data['num']] += alpha_v * 1.0  # единичная дисперсия всех шумов
            # TODO: поменять 1 на произвольные числа на рёбрах

    # Вычислить дисперсии во всех вершинах как сумму квадратов коэффициентов...
    variance = {}  # словарь "вершина -> дисперсия в этой вершине"
    for v in orientation.nodes():
        if v in beta:
            variance[v] = np.sum(beta[v] ** 2)
        else:
            variance[v] = np.inf

    return variance, beta

var, beta = calc_variance(orientation, alpha_hat, source)
#var, beta = calc_variance(orientation, alpha, source)
#print(var)
print("Дисперсии на вершинах:")
for v in orientation.nodes():
    print(v, "->", var[v], "  => resistance distance(s, v) =", nx.resistance_distance(G, source, v))

sum_currents_sources = 0
rhs = {}
for u in orientation.nodes():
    #u_ind = list(G.nodes()).index(u)
    sum_currents = 0.0
    for _, v, data in orientation.out_edges(u, data=True):
        #v_ind = list(G.nodes()).index(v)
        sum_currents += beta[v][data['num']]
    for v, _, data in orientation.in_edges(u, data=True):
        #v_ind = list(G.nodes()).index(v)
        sum_currents -= beta[u][data['num']]
    print(f"Вершина {u}: сумма токов равна {sum_currents}")
    rhs[u] = sum_currents
    sum_currents_sources += sum_currents
print("Сумма правых частей =", sum_currents_sources)


"""
print("Упрощенная модель...")
alpha = alpha0.copy()
disp = np.zeros(len(digraph.nodes()))
for step in range(num_steps):
    print(f"Шаг {step + 1}")
    alpha, disp = improve_alphas_oversimplified(digraph, source, alpha, disp)
    print("alpha = ", alpha)
    #print("beta = ", beta)
    print("variance = ", disp)
print("\nОтвет:")
print(digraph.edges())
print("alpha = ", alpha)
#print("beta = ", beta)
print("disp = ", disp)
# TODO: вычислить расстояние между предыдущим и следующим приближениями

for i in range(len(digraph.edges())):
    print(list(digraph.edges())[i], '->', alpha[i])
"""



print("ПЕРЕЧИСЛЕНИЕ ВСЕХ РЁБЕР...")
for u, v, data in digraph.edges(data=True):
    print(u, v, "->", f"beta[{v}][{u},{v}] = {beta[v][data['num']]}", f"alpha[{u},{v}] = {alpha[data['num']]}")




# Расчет матрицы дисперсий между всеми парами вершин...

var_matrix = np.zeros((len(G.nodes), len(G.nodes)))  # матрица дисперсий
nodes_list = []  # все вершины графа в порядке перечисления
cnt = 0
alpha_history = []
beta_history = [[] for _ in range(len(G.nodes))]
sum_potentials = np.zeros(len(G.nodes))
for src in G.nodes():
    print("\n\nИсточник =", src)
    # вычисление начальных приближений для коэффициентов
    alpha0, beta0 = get_initial_alphas(digraph, src)
    alpha = alpha0[:]
    beta = beta0[:, :]
    # итерации...
    print("Шаги: ")
    for step in range(num_steps):
        print(f" {step + 1}", end='')
        alpha, beta = improve_alphas(digraph, src, alpha, beta)
    alpha_history.append(alpha)
    src_ind = digraph.nodes[src]['vert_num']
    beta_history[src_ind] = beta
    var_matrix[cnt, :] = np.sum(beta ** 2, axis=1)
    nodes_list.append(src)
    cnt += 1
    #print("alpha = ", alpha)
    #print("beta = ", beta)
    #print("variance = ", np.sum(beta ** 2, axis=1))
    potentials = calc_potentials(digraph, src, beta)
    #print("potentials = ", potentials)
    #print("variances = ", var_matrix[cnt - 1, :])
    sum_potentials += potentials
print("\nМатрица дисперсий:")
print(var_matrix)
print("Вершины:")
print(nodes_list)
print("Средние дисперсии для разных источников:")
print(np.mean(var_matrix, axis=1))  # TODO: разобраться, axis=1 - это усреднение по источникам или стокам?
print("Коэффициенты alpha:")
for line in alpha_history:
    print(line)
print("Средние alpha:")
avg_alpha = np.mean(np.vstack(alpha_history), axis=0)
print(avg_alpha.shape)
print(avg_alpha)


print("Узлы:", nodes_list)
print("МАТРИЦА")  # ЦЕН ДЕЦЕНТРАЛИЗАЦИИ")
sum_rows = np.zeros(len(digraph.nodes))
for s in digraph.nodes():
    row = []
    for v in digraph.nodes():
        s_ind = digraph.nodes[s]['vert_num']
        v_ind = digraph.nodes[v]['vert_num']
        r = var_matrix[s_ind, v_ind]
        d = nx.resistance_distance(G, s, v)
        p = r / d if d != 0 else 0
        row.append(p)
        print("%.2f" % p, end=' ')
    sum_rows += np.array(row)
    print()
print("avg price = ", sum_rows / len(digraph.nodes))
mean_price = sum_rows / len(digraph.nodes)

f_matrix = np.zeros((len(G.nodes), len(G.nodes)))  # матрица правых частей Lu = f
for i in range(len(G.nodes)):  # i - строка матрицы дисперсий
    # i-я вершина - это источник
    for j in range(len(G.nodes)):  # j - столбец матрицы дисперсий
        # перечислить всех соседей j-й вершины...
        for _, v in G.edges(nodes_list[j]):
            v_ind = nodes_list.index(v)
            f_matrix[i, j] += var_matrix[i, v_ind] - var_matrix[i, j]
print("f_matrix =")
for i in range(len(G.nodes)):
    for j in range(len(G.nodes)):
        print("%.4f" % f_matrix[i, j], end=' ')
    print()

"""
v1 = 0
v2 = 33
cluster1 = []
cluster2 = []
print("кластеризация:")
for i in range(len(G.nodes)):  # i - строка матрицы дисперсий
    #if f_matrix[i, nodes_list.index(v1)] > f_matrix[i, nodes_list.index(v2)]:
    if var_matrix[i, nodes_list.index(v1)] < var_matrix[i, nodes_list.index(v2)]:
        cluster1.append(nodes_list[i])
    else:
        cluster2.append(nodes_list[i])
    #print(i, f_matrix[i, nodes_list.index(v1)], f_matrix[i, nodes_list.index(v2)])
    print(i, var_matrix[i, nodes_list.index(v1)], var_matrix[i, nodes_list.index(v2)])
print("кластер 1 = ", cluster1)
print("кластер 2 = ", cluster2)
"""

print("СУММАРНЫЙ ПОТЕНЦИАЛ", sum_potentials)
avg_rhs = {}
for u in digraph.nodes():
    u_ind = digraph.nodes[u]['vert_num']
    sum_currents = 0
    for _, v in digraph.out_edges(u):
        v_ind = digraph.nodes[v]['vert_num']
        sum_currents += sum_potentials[v_ind] - sum_potentials[u_ind]
        #edge_ind = digraph.edges[u, v]['num']  # индекс ребра (u, v)
        #edge2_ind = digraph.edges[v, u]['num']  # индекс ребра (v, u)
        #sum_currents += beta[v_ind][edge_ind] - beta[u_ind][edge2_ind]
    print(f"Вершина {u}: сумма токов равна {sum_currents}")
    avg_rhs[u] = sum_currents / len(G.nodes)  # ??? / digraph.degree(u)

#beta_mean = np.mean(np.vstack(beta_history), axis=1)
#print("Средние beta:")
#print(beta_mean)
print("avg_rhs = ", avg_rhs)


# усредняем по источникам (среднее по столбцам матрицы)
mean_variances = np.mean(var_matrix, axis=0)
mean_rhs = np.mean(f_matrix, axis=0) #/ np.array([G.degree(v) for v in nodes_list])
print("Узлы: ", nodes_list)
print("mean_variances =", mean_variances)
print("mean_rhs =", mean_rhs)





"""
rho = np.zeros((len(G.nodes()), len(G.nodes())))
# Расчет суммы beta по исходящим ребрам
for src in digraph.nodes():
    for v in digraph.nodes():
        for v, w, data in digraph.out_edges(v, data=True):
            # w - вершина, в которую идет ребро из v
            src_ind = digraph.nodes[src]['vert_num']
            v_ind = digraph.nodes[v]['vert_num']
            edge_ind = data['num']
            rho[src, v] += beta_history[src_ind][v_ind, edge_ind]

print("rho = ")
print(rho)
print("mean rho =", np.mean(rho, axis=1))
# какой будет средняя ошибка на графе, если источником будет выбранная вершина?
"""

"""
# Расчет для каждого ребра e средней величины beta[v, e], где u - источник
# (среднее участие ребра при передаче информации по графу - аналог betweenness)
avg_beta = np.zeros(len(digraph.edges()))
avg_beta_2 = np.zeros(len(digraph.edges()))
for edge_ind in range(len(digraph.edges())):
    avg_beta[edge_ind] = np.mean(np.array(
        [[beta_history[src_ind][v_ind, edge_ind] for v_ind in range(len(digraph.nodes()))] for src_ind in range(len(digraph.nodes()))]))
    avg_beta_2[edge_ind] = np.mean(np.array(
        [[beta_history[src_ind][v_ind, edge_ind] ** 2 for v_ind in range(len(digraph.nodes()))] for src_ind in range(len(digraph.nodes()))]))
print("Ребра ", digraph.edges())
print("avg_beta = ", avg_beta)
for i, (val, val2) in enumerate(zip(avg_beta, avg_beta_2)):
    print(edges_list[i], '->', val, ';', val2)
"""



import pandas as pd
from centralities import compute_centralities, calc_ranking

df = pd.DataFrame()
df['vert'] = nodes_list
df['vert_no'] = list(range(1, len(nodes_list) + 1))
df['D_v'] = mean_variances
df['f_v'] = mean_rhs
df['our_rank_D_v'] = calc_ranking(df['D_v'], method="descending")
df['our_rank_f_v'] = calc_ranking(df['f_v'])

df1 = compute_centralities(G, nodes_list)
df = pd.concat([df, df1], axis=1)

df.to_excel('result.xlsx', sheet_name='Лист1', index=False)


import matplotlib.pyplot as plt

# Вычисляем позиции узлов (алгоритм spring_layout помогает избежать наложения)
pos = nx.spring_layout(G, seed=42)

# Рисуем граф
nx.draw(
    #G,
    orientation,
    pos,
    #with_labels=True,  # Показывать метки узлов  # убрать, если надо поменять метки
    node_color="lightblue",  # Цвет узлов
    node_size=600,  # Размер узлов
    font_size=12,  # Размер шрифта меток
    font_weight="bold",  # Жирность шрифта
    arrows=True  # Для DiGraph стрелки рисуются по умолчанию
)

# Теперь добавляем метки
#nx.draw_networkx_labels(orientation, pos=pos, labels=dict(zip(range(0, len(orientation.nodes)), range(1,len(orientation.nodes) + 1))), font_size=10)

#plt.savefig("fig2.eps", format='eps')
# Показываем график
plt.show()


print("rhs = ", rhs)
from matplotlib.colors import TwoSlopeNorm

nx.set_node_attributes(orientation, rhs, "rhs")
# --- 2. Нормализация вокруг нуля ---
rhs_min = min(rhs.values())
rhs_max = max(rhs.values())
# TwoSlopeNorm делает так, чтобы 0 был ровно серединой палитры
norm = TwoSlopeNorm(vmin=rhs_min, vcenter=0.0, vmax=rhs_max)
cmap = plt.cm.coolwarm

node_colors = [cmap(norm(rhs[n])) for n in orientation.nodes]

#pos = nx.spring_layout(orientation, seed=42)
pos = nx.spring_layout(G, seed=42)

fig, ax = plt.subplots(figsize=(9, 7))

nodes = nx.draw_networkx_nodes(
    orientation, pos,
    node_color=node_colors,   # <-- список RGB(A) кортежей
    node_size=450,
    edgecolors="black",
    linewidths=0.6,
    ax=ax,
)
nx.draw_networkx_edges(orientation, pos, alpha=0.3, ax=ax)
nx.draw_networkx_labels(orientation, pos, font_size=7, font_color="black", ax=ax)

sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
sm.set_array([])  # формальность для совместимости
cbar = fig.colorbar(sm, ax=ax, shrink=0.8, pad=0.02)
cbar.set_label("Значение узла")

ax.set_title(f"Источник - {source}")
ax.axis("off")
plt.tight_layout()
plt.show()





print("avg_rhs = ", avg_rhs)

nx.set_node_attributes(G, avg_rhs, "avg_rhs")
# --- 2. Нормализация вокруг нуля ---
avg_rhs_min = min(avg_rhs.values())
#avg_rhs_min = -1.0
avg_rhs_max = max(avg_rhs.values())
# TwoSlopeNorm делает так, чтобы 0 был ровно серединой палитры
norm = TwoSlopeNorm(vmin=avg_rhs_min, vcenter=0.0, vmax=avg_rhs_max)
cmap = plt.cm.coolwarm

node_colors = [cmap(norm(avg_rhs[n])) for n in G.nodes]

# расчет сообществ в графе
#node_colors = [cmap(norm(avg_rhs_max if var_matrix[nodes_list.index('Trigger'), nodes_list.index(n)] < var_matrix[nodes_list.index('Jet'), nodes_list.index(n)] else avg_rhs_min)) for n in G.nodes]

pos = nx.spring_layout(G, seed=42)

fig, ax = plt.subplots(figsize=(9, 7))

nodes = nx.draw_networkx_nodes(
    G, pos,
    node_color=node_colors,   # <-- список RGB(A) кортежей
    node_size=450,
    edgecolors="black",
    linewidths=0.6,
    ax=ax,
)
nx.draw_networkx_edges(G, pos, alpha=0.3, ax=ax)
#nx.draw_networkx_labels(G, pos, font_size=7, font_color="black", ax=ax)
nx.draw_networkx_labels(G, pos=pos, labels=dict(zip(G.nodes, range(1,len(G.nodes) + 1))), font_size=10)


sm = plt.cm.ScalarMappable(cmap=cmap, norm=norm)
sm.set_array([])  # формальность для совместимости
cbar = fig.colorbar(sm, ax=ax, shrink=0.8, pad=0.02)
#cbar.set_label("Значение узла")

#ax.set_title(f"Источник - {source}")
ax.axis("off")
plt.tight_layout()
plt.savefig("avg1_no.png", dpi=300)
plt.show()


#plt.scatter(mean_variances, mean_rhs)
#plt.scatter(mean_variances, mean_price)

fig, ax = plt.subplots(figsize=(9, 7))

#plt.title('Базовая диаграмма рассеяния')
plt.xlabel(r'$D_v$', fontsize=16)
colors = [cmap(norm(mean_rhs[i])) for i in range(len(G.nodes))]
plt.scatter(mean_variances, mean_price, c=colors, s=100)
#plt.xlabel('f_v')
#plt.ylabel('f_v')
plt.ylabel(r'$p_v$', fontsize=16)
for x_coord, y_coord, label in zip(mean_variances, mean_price, map(str, range(1, len(G.nodes) + 1))):
    plt.text(x_coord, y_coord, label, fontsize=8)  # Размещаем текст
plt.savefig("dep2.png", dpi=300)
plt.show()


fig, ax = plt.subplots(figsize=(9, 7))

#plt.title('Базовая диаграмма рассеяния')
plt.xlabel(r'$D_v$', fontsize=16)
#colors = [cmap(norm(mean_rhs[i])) for i in range(len(G.nodes))]
plt.scatter(mean_variances, mean_rhs, s=100)
#plt.xlabel('f_v')
#plt.ylabel('f_v')
plt.ylabel(r'$f_v$', fontsize=16)
for x_coord, y_coord, label in zip(mean_variances, mean_rhs, map(str, range(1, len(G.nodes) + 1))):
    plt.text(x_coord, y_coord, label, fontsize=8)  # Размещаем текст
plt.savefig("dep3.png", dpi=300)
plt.show()
