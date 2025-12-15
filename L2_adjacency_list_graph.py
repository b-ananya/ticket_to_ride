from typing import Set, List, Dict, Tuple
from graph_base_class import Edge, GraphBaseClass


# Implement Graph using an adjacency list as the underlying representation
class AdjacencyListGraph(GraphBaseClass):

    # if is_directed is true, this should be a directed graph.  If false, it's an undirected graph
    # Make sure your implementation accounts for node order on an edge for directed and is neutral for undirected
    # super sets a property self.is_directed to the parameter value
    def __init__(self, is_directed:bool) -> None:
        self.nodes:Dict = dict()
        self.id_to_name =  {}
        self.id_to_location = {}
        
        super().__init__(is_directed)
    
    # Adds a node named "name" to the graph.
    def add_node(self, id:any, name, location) -> None:
        self.nodes.setdefault(id, set())
        self.id_to_name.setdefault(id, name)
        self.id_to_location.setdefault(id, location)

    # Removes the node named "name" and all arcs connected to it
    def remove_node(self, id:any) -> None:
        self.nodes.pop(id)
        self.id_to_name.pop(id)
        self.id_to_location.pop(id)

        to_remove = set()
        for node in self.nodes:
            for edge in self.nodes[node]:
                if edge.finish == id:
                    to_remove.add(edge)
            self.nodes[node] = self.nodes[node] - to_remove

    
    # Gets a set of the names of all nodes in the graph
    def get_nodes(self) -> Set[any]:
        ids = set()
        for key in self.nodes.keys():
            ids.add(key)
        return ids

    # Returns True if the node name1 is connected to the node name2 and False otherwise
    def is_connected(self, id1:any, id2:any) -> None:
        if self.nodes.get(id1, False) == False:
            return False
        
        connected: set = self.nodes.get(id2)
        for edge in connected:
            if edge.finish == id2:
                return True

        return False

    # Adds an edge from node start to node finish with the weight specified
    def add_edge(self, start:any, finish:any, weight:int) -> None:
        if self.nodes.get(start, False) == False:
            return
        
        edge = Edge(start, finish, weight)
        connected: set = self.nodes.get(start)
        connected.add(edge)

    # Returns a set of the names of nodes adjacent to the given node (i.e. there's an arc from the node to the neighbor)
    def get_neighbors(self, id:str) -> Set[any]:
        connected: set = self.nodes.get(id)
        adjacent = set()
        for edge in connected:
            adjacent.add(edge.finish)

        return adjacent
    
    # Gets a set of edges leading out of the given node
    def get_edges(self, id:str) -> Set[Edge]:
        connected = self.nodes.get(id)
        return connected

    def get_location(self, id):
        return self.id_to_location[id]

    def get_friendly_name(self, id):
        return self.id_to_name[id]