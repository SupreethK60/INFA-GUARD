import networkx as nx

def create_graph(topology, n):

    if topology == "chain":
        return nx.path_graph(n)

    elif topology == "star":
        return nx.star_graph(n - 1)

    elif topology == "random":
        return nx.erdos_renyi_graph(n, 0.3)

    else:
        raise ValueError("Unknown topology")