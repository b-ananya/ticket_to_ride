from math import sqrt
import sys
from typing import Dict, List, Set, Tuple
from priority_queue import PriorityQueue
from L2_adjacency_list_graph import AdjacencyListGraph

# You do not need to change this class.  It is used as the return type for get_minimum_path
class RouteInfo:
    def __init__(self, 
                 route: List[Tuple[str, str]], # list of tuples of friendly names for the start and destination cities
                 route_ids: List[Tuple[int, int]], # list of tuples of ids for the start and destination cities
                 cost: int) -> None: # the total cost of the route from start to destination
        self.route = route
        self.route_ids = route_ids
        self.cost = cost

# TODO: Implement the methods on the PathFinder class using an underlying graph representation
# of your choice. Feel free to use your graph classes from the practice exercises; copy the appropriate
# files into your project and import the classes at the top of this file.
# NOTE: You can assume that graphs are directed
class PathFinder:
    def __init__(self) -> None:
        self.graph = AdjacencyListGraph(True)
        self.id_to_route= {}
        self.id_route_ids = {}
        pass

    # TODO: adds an edge to the graph, using a the id of the start node and id of the finish node
    # NOTE: You can assume that graphs are directed and do not have to add multiple edges here (extra edges should be added by the caller)
    def add_edge(self, start_id: int, finish_id:int , cost: float) -> None:
        self.graph.add_edge(start_id, finish_id, cost)
        pass

    # TODO: adds a node to the graph, passing in the id, friendly name, and location of the node.
    # location is a tuple with the x and y coordinates of the location
    def add_node(self, id: int, name: str, location: Tuple[float, float]) -> None:
        self.graph.add_node(id, name, location)
        pass

    # TODO: calculates the minimum path using the id of the start city and id of the destination city, using A*
    # Returns a RouteInfo object that contains the edges for the route.  See RouteInfo above for attributes
    # Note: This implementation must use A* to get full credit. 
    def get_minimum_path(self, start_city_id: int, destination_id:int ) -> RouteInfo:
        
        visited = set()

        for id in self.graph.get_nodes():
            self.id_to_route.setdefault(id, [])
            self.id_route_ids.setdefault(id, [])


        table = {}
        for id in self.graph.get_nodes():
            table[id] = None
        queue = PriorityQueue()

        table[start_city_id] = 0
        queue.enqueue(0, start_city_id)

        while queue.size() > 0:
            cur_city_id = queue.dequeue()

            #stop searching if destination reached
            if cur_city_id == destination_id:
                break
            
            #go to next node if already visited
            if cur_city_id in visited:
                continue

            edges = self.graph.get_edges(cur_city_id)
            for edge in edges:
                distance = edge.weight + table[cur_city_id]

                if table[edge.finish] == None or distance < table[edge.finish]:
                    table[edge.finish] = distance
                    #add in heuristic of the distance between edge.finish and the final node to the distance when enqueueing
                    finish_location: Tuple[float, float] = self.graph.get_location(destination_id)
                    start_location: Tuple[float, float] = self.graph.get_location(edge.finish)
                    estimate = sqrt((start_location[0] - finish_location[0])**2 + (start_location[1] - finish_location[1])**2)

                    queue.enqueue(distance + estimate, edge.finish)
                    
                    self.id_route_ids[edge.finish] = self.id_route_ids[cur_city_id] + [(edge.start, edge.finish)]
                    name1 = self.graph.get_friendly_name(edge.start)
                    name2 = self.graph.get_friendly_name(edge.finish)
                    self.id_to_route[edge.finish] = self.id_to_route[cur_city_id] + [((name1, name2))]
        
        cost = table[destination_id]



        route_info = RouteInfo(self.id_to_route[destination_id], self.id_route_ids[destination_id], cost)
        return route_info
        

