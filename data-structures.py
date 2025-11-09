from typing import Union

class Edge:
    def __init__(self, from_node: int, to_node:int, weight: float):
        self.from_node: int = from_node
        self.to_node: int = to_node
        self.weight: float = weight
    
    def __str__(self):
        return f"Edge({self.from_node}->{self.to_node}, w={self.weight})"

    __repr__ = __str__

class Node:
    def __init__(self, index: int, label=None):
        self.index: int = index
        self.edges: dict = {}
        self.label: str = label

    def __str__(self):
        # represent node with its index and neighbor list (sorted)
        if self.edges:
            neighbors = sorted(self.edges.keys())
            return f"Node({self.index}, edges={neighbors})"
        return f"Node({self.index})"
    
    __repr__ = __str__
    
    def num_edges(self) -> int:
        return len(self.edges)
    
    def get_edge(self, neighbor: int) -> Union[Edge, None]:
        if neighbor in self.edges:
            return self.edges[neighbor]
        return None
    
    def add_edge(self, neighbor: int, weight: float):
        self.edges[neighbor] = Edge(self.index, neighbor, weight)

    def remove_edge(self, neighbor: int):
        if neighbor in self.edges:
            del self.edges[neighbor]

    def get_edge_list(self) -> list:
        result = []
        neighbors = (list)(self.edges.keys())
        neighbors.sort()

        for n in neighbors:
            result.append(self.edges[n])
        return result
    
class Graph:
    def __init__(self, num_nodes: int, undirected: bool=False):
        self.num_nodes: int = num_nodes
        self.undirected: bool = undirected
        self.nodes: list = [Node(j) for j in range(num_nodes)]

    def __str__(self):
        return f"{self.nodes}"
    
    def get_edge(self, from_node: int, to_node: int) -> Union[Edge, None]:
        if from_node < 0 or from_node >= self.num_nodes:
            raise IndexError
        if to_node < 0 or from_node >= self.num_nodes:
            raise IndexError
        return self.nodes[from_node].get_edge(to_node)
    
    def is_edge(self, from_node: int, to_node: int) -> bool:
        return self.get_edge(from_node, to_node) is not None
    
    def make_edge_list(self) -> list:
        all_edges: list = []
        for node in self.nodes:
            for edge in node.dges.values():
                all_edges.append(edge)
        return all_edges
    
    def insert_edge(self, from_node: int, to_node: int, weight: float):
        if from_node < 0 or from_node > self.num_nodes:
            raise IndexError
        if to_node < 0 or to_node > self.num_nodes:
            raise IndexError
        
        self.nodes[from_node].add_edge(to_node, weight)

        if self.undirected:
            self.nodes[to_node].add_edge(from_node, weight)
    
    def remove_edge(self, from_node: int, to_node: int):
        if from_node < 0 or from_node > self.num_nodes:
            raise IndexError
        if to_node < 0 or to_node > self.num_nodes:
            raise IndexError
        
        self.nodes[from_node].remove_edge(to_node)

        if self.undirected:
            self.nodes[to_node].remove_edge(from_node)


graph = Graph(5, undirected=False)
graph.insert_edge(0, 1, 1)
graph.insert_edge(0, 3, 1)
graph.insert_edge(0, 4, 3)
graph.insert_edge(1, 2, 2)
graph.insert_edge(1, 4, 1)
graph.insert_edge(1, 4, 1)
graph.insert_edge(3, 4, 3)
graph.insert_edge(4, 3, 3)
graph.insert_edge(4, 2, 3)

print(graph)