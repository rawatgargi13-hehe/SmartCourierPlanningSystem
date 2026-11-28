
# =====================================================
# CourierX - Dijkstra's Shortest Path Algorithm
# =====================================================

import heapq
from data import delivery_graph


def dijkstra(graph, start):

    # Initialize distances
    distances = {
        node: float("inf") for node in graph
    }

    distances[start] = 0

    # Store previous nodes for path reconstruction
    previous = {
        node: None for node in graph
    }

    # Priority queue
    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(
            priority_queue
        )

        # Ignore outdated entries
        if current_distance > distances[current_node]:
            continue

        # Visit neighboring nodes
        for neighbor, weight in graph[current_node].items():

            distance = current_distance + weight

            if distance < distances[neighbor]:

                distances[neighbor] = distance
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (distance, neighbor)
                )

    return distances, previous


# Reconstruct shortest path
def get_path(previous, destination):

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    return path


# =====================================================
# Main Program
# =====================================================

if __name__ == "__main__":

    start = "Warehouse"

    distances, previous = dijkstra(
        delivery_graph, start
    )

    print("\n===================================")
    print("       COURIERX DIJKSTRA")
    print("===================================")

    print("\nStarting Location:", start)

    for destination in delivery_graph:

        if destination == start:
            continue

        path = get_path(previous, destination)

        print("\nDestination:", destination)
        print("Shortest Path:", " -> ".join(path))
        print("Total Distance:", distances[destination], "km")

    print("\n===================================")
    print("ALGORITHM ANALYSIS")
    print("===================================")

    print("Algorithm: Dijkstra's Algorithm")
    print("Technique: Greedy Algorithm")
    print("Time Complexity: O((V + E) log V)")
    print("Space Complexity: O(V + E)")
