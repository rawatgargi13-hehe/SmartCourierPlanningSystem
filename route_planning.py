
from data import delivery_graph
from graph import dijkstra, get_path


def nearest_neighbour_route(graph, start, destinations):
    # Calculate shortest distances between all locations
    shortest_distances = {}
    previous_nodes = {}

    for location in graph:
        distances, previous = dijkstra(graph, location)
        shortest_distances[location] = distances
        previous_nodes[location] = previous

    unvisited = set(destinations)
    current = start
    route = [start]
    total_distance = 0

    # Visit the nearest unvisited destination
    while unvisited:
        next_location = min(
            unvisited,
            key=lambda location: shortest_distances[current][location]
        )

        total_distance += shortest_distances[current][next_location]
        route.append(next_location)

        unvisited.remove(next_location)
        current = next_location

    # Return to warehouse
    total_distance += shortest_distances[current][start]
    route.append(start)

    # Expand shortest paths to show actual roads
    full_route = []

    for i in range(len(route) - 1):
        source = route[i]
        destination = route[i + 1]

        path = get_path(
            previous_nodes[source],
            destination
        )

        if i > 0:
            path = path[1:]

        full_route.extend(path)

    return route, full_route, total_distance


if __name__ == "__main__":
    start = "Warehouse"

    # Destinations of the selected parcels
    destinations = ["B", "C", "D"]

    route, full_route, total_distance = nearest_neighbour_route(
        delivery_graph,
        start,
        destinations
    )

    print("===================================")
    print(" COURIERX ROUTE PLANNING")
    print("===================================")

    print("Delivery Order:", " -> ".join(route))
    print("Actual Road Path:", " -> ".join(full_route))
    print("Total Distance:", total_distance, "km")

    print("\n===================================")
    print(" ALGORITHM ANALYSIS")
    print("===================================")
    print("Algorithm: Nearest Neighbour TSP")
    print("Technique: Greedy Approximation")
    print("Time Complexity: O(k^2) after shortest-path preprocessing")
    print("Space Complexity: O(V^2)")
