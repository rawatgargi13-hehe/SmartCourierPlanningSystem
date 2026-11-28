
import time
import random
import matplotlib.pyplot as plt

from sorting import merge_sort
from knapsack import knapsack
from graph import dijkstra
from data import delivery_graph


# Generate test parcels
def generate_parcels(size):
    parcels = []

    for i in range(size):
        parcels.append({
            "id": f"P{i}",
            "destination": "A",
            "weight": random.randint(1, 10),
            "value": random.randint(10, 100),
            "deadline": random.randint(1, 10),
            "priority": random.randint(1, 5)
        })

    return parcels


# Measure execution time
def measure_time(function):
    start = time.perf_counter()
    function()
    end = time.perf_counter()

    return end - start


# Performance testing
def run_performance_test():

    sizes = [10, 50, 100, 200]

    sorting_times = []
    knapsack_times = []

    print("===================================")
    print(" COURIERX PERFORMANCE REPORT")
    print("===================================")

    # Test Merge Sort and Knapsack
    for size in sizes:

        test_parcels = generate_parcels(size)

        sorting_time = measure_time(
            lambda: merge_sort(test_parcels.copy())
        )

        sorting_times.append(sorting_time)

        knapsack_time = measure_time(
            lambda: knapsack(test_parcels, 60)
        )

        knapsack_times.append(knapsack_time)

    # Display results
    print("\nDataset Size | Merge Sort | Knapsack")

    for i in range(len(sizes)):
        print(
            sizes[i],
            "|",
            round(sorting_times[i], 6),
            "|",
            round(knapsack_times[i], 6)
        )

    # Test Dijkstra's Algorithm
    dijkstra_time = measure_time(
        lambda: dijkstra(delivery_graph, "Warehouse")
    )

    print("\nDijkstra Execution Time:",
          round(dijkstra_time, 6), "seconds")

    # Performance chart
    plt.figure(figsize=(9, 5))

    plt.plot(
        sizes,
        sorting_times,
        marker="o",
        label="Merge Sort"
    )

    plt.plot(
        sizes,
        knapsack_times,
        marker="s",
        label="0/1 Knapsack"
    )

    plt.xlabel("Number of Parcels")
    plt.ylabel("Execution Time (seconds)")
    plt.title("CourierX Algorithm Performance")

    plt.legend()
    plt.grid(True)

    plt.savefig("performance_chart.png")
    plt.show()

    print("\nPerformance chart saved as performance_chart.png")

    print("\n===================================")
    print(" ALGORITHM ANALYSIS")
    print("===================================")
    print("Merge Sort: O(n log n)")
    print("0/1 Knapsack: O(n * W)")
    print("Dijkstra: O((V + E) log V)")


if __name__ == "__main__":
    run_performance_test()
