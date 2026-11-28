
# CourierX – Intelligent Courier Planning System

## 1. Problem Statement
Courier companies need to deliver multiple parcels to different locations while considering vehicle capacity, parcel priorities, delivery deadlines and travel distances.

CourierX is designed to generate an efficient parcel packing plan and an approximate delivery route using algorithms studied in Analysis and Design of Algorithms.

## 2. Objectives
- Prioritize parcels according to deadlines and priority.
- Select parcels within the vehicle's weight capacity.
- Find shortest paths between delivery locations.
- Generate an approximate delivery route.
- Analyze algorithm execution time and performance.

## 3. Input
- Parcel ID
- Destination
- Weight
- Value
- Delivery deadline
- Priority
- Delivery location graph
- Vehicle capacity

## 4. Algorithms Used

### 4.1 Merge Sort
Sorts parcels by earliest deadline and then higher priority.

- Technique: Divide and Conquer
- Time Complexity: O(n log n)
- Space Complexity: O(n)

### 4.2 0/1 Knapsack
Uses Dynamic Programming to maximize the total value of selected parcels within the vehicle's weight capacity.

- Technique: Dynamic Programming
- Time Complexity: O(n × W)
- Space Complexity: O(n × W)

Here, n represents the number of parcels and W represents vehicle capacity.

### 4.3 Dijkstra's Algorithm
Calculates the shortest paths between delivery locations using a weighted graph.

- Technique: Greedy Algorithm
- Time Complexity: O((V + E) log V)
- Space Complexity: O(V + E)

Here, V represents vertices and E represents edges.

### 4.4 Nearest Neighbor TSP
Generates an approximate delivery route by repeatedly visiting the nearest unvisited destination.

- Technique: Greedy Approximation
- Route selection time: O(k²), after shortest-path distances are available.
- Space Complexity: O(V²) for the shortest-distance matrix.

Here, k represents the number of delivery destinations.

## 5. System Constraints and Assumptions
- The vehicle has a fixed maximum carrying capacity.
- Parcel weights and values are treated as positive numerical values.
- Each parcel is either selected completely or not selected.
- Delivery locations are represented as vertices in a weighted graph.
- Road distances are represented by positive edge weights.
- The delivery graph is treated as an undirected graph.
- The Nearest Neighbor approach generates an approximate route and does not guarantee the globally shortest possible route.

## 6. Output
- Sorted parcel list
- Selected parcels
- Total packed weight and value
- Shortest paths and distances
- Approximate delivery route
- Total route distance
- Algorithm performance report

## 7. Tools and Technologies
- Python
- Streamlit
- Pandas
- Matplotlib
- NetworkX

## 8. Performance Analysis
The performance module measures the execution time of Merge Sort and 0/1 Knapsack for different dataset sizes.

It also measures Dijkstra's execution time on the delivery graph.

A performance chart is generated to compare the execution times of the sorting and dynamic programming algorithms.

## 9. Limitations
- The system uses a predefined sample dataset.
- The route planning method is approximate and may not produce the optimal route.
- The current system simulates courier planning and does not use live GPS or real-time traffic information.
- Performance measurements may vary depending on the computer and dataset size.

## 10. Conclusion
CourierX combines sorting, dynamic programming, graph algorithms and approximation techniques to simulate an intelligent courier planning system.

It demonstrates how algorithmic techniques can help prioritize parcels, optimize vehicle loading, calculate shortest paths and plan delivery routes efficiently.
