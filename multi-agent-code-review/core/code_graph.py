import networkx as nx

class CodeGraph:
    def __init__(self):
        self.graph = nx.DiGraph()

    def add_dependency(self, a, b):
        self.graph.add_edge(a, b)

    def get_related(self, node, depth=2):
        return list(nx.single_source_shortest_path(self.graph, node, cutoff=depth).keys())
