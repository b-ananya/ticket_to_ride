import json
from typing import List, Set, Tuple, Dict

from path_finding import PathFinder, RouteInfo


class TicketToRide:
    def __init__(self) -> None:
        self.path_finder = PathFinder()
        self._load_map_data()

    def get_minimum_path_for_ticket(self, start: int, finish: int) -> RouteInfo:
        return self.path_finder.get_minimum_path(start, finish)

    
    def _load_map_data(self):
        with open("game_city_locations.json", "r", encoding="utf-8") as file_data:
            path_data = json.loads(file_data.read())
            for node in path_data["cities"]:
                self.path_finder.add_node(node["id"], node["name"], node["location"])

            # TODO: Update load_map_data to load the tracks into your graph
            # Use the example for cities above, and open game_city_locations.json to see the fields for "tracks"
            # IMPORTANT: TicketToRide is an undirected graph, so add edges accordingly!
            for track in path_data["tracks"]:
                
                city1 = track["city_1"]
                city2 = track["city_2"]
                for city in path_data["cities"]:
                    if city["name"] == city1:
                        city1_id = city["id"]
                    if city["name"] == city2:
                        city2_id = city["id"]

                self.path_finder.add_edge(city1_id, city2_id, track["distance"])
                self.path_finder.add_edge(city2_id, city1_id, track["distance"])
                pass

