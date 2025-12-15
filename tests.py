from ticket_to_ride import TicketToRide

game = TicketToRide()
route = game.get_minimum_path_for_ticket(9, 11)
print(route.route_ids)
print(route.cost)