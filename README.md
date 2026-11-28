
# 📦 Smart Courier Planning System

### 🚚 Intelligent Parcel & Delivery Route Optimization

**ADA Capstone Project | Smart Courier**

*Plan Smarter. Pack Better. Deliver Efficiently.*

---

## 🌟 About the Project

**Smart Courier Planning System** is an algorithm-based application developed as part of the **Analysis and Design of Algorithms (ADA) Capstone Project**.

The system simulates intelligent courier operations by combining sorting, dynamic programming, graph algorithms, and approximation techniques to make parcel selection and delivery route planning more efficient.

It provides an interactive dashboard built with Streamlit to demonstrate the working and performance of different algorithms.

## ✨ Key Features

| Feature | Description |
|---|---|
| 📋 Parcel Management | Organizes parcels based on deadlines and priority |
| 📦 Package Optimization | Selects valuable parcels within vehicle capacity |
| 🗺️ Shortest Path | Calculates shortest paths between delivery locations |
| 🚚 Route Planning | Generates an approximate delivery route |
| 📊 Performance Analysis | Measures and compares algorithm execution times |

## 🧠 Algorithms Implemented

The project demonstrates four important algorithmic techniques:

| Algorithm | Design Technique | Application |
|---|---|---|
| 🔀 Merge Sort | Divide and Conquer | Parcel prioritization |
| 🎒 0/1 Knapsack | Dynamic Programming | Optimal parcel selection |
| 📍 Dijkstra's Algorithm | Greedy Algorithm | Shortest path calculation |
| 🚛 Nearest Neighbor TSP | Greedy Approximation | Delivery route planning |

## 📐 Algorithm Complexity

| Algorithm | Time Complexity | Space Complexity |
|---|---|---|
| Merge Sort | O(n log n) | O(n) |
| 0/1 Knapsack | O(n × W) | O(n × W) |
| Dijkstra | O((V + E) log V) | O(V + E) |
| Nearest Neighbor TSP | O(k²) route selection | O(V²) distance matrix |

*Note: W = vehicle capacity, V = vertices, E = edges, and k = delivery destinations. The route-selection complexity excludes shortest-path preprocessing.*

## 📊 Sample Project Results

The following results were obtained from the implemented sample dataset:

| Parameter | Result |
|---|---|
| 🚚 Vehicle Capacity | 60 kg |
| 📦 Selected Parcel Weight | 60 kg |
| 💰 Maximum Selected Value | 650 |
| 📍 Shortest Path to E | 12 km |
| 🛣️ Approximate Route | Warehouse → B → C → D → Warehouse |
| 📏 Total Route Distance | 21 km |

## 📈 Performance Analysis

The performance module evaluates algorithm execution time across different dataset sizes.

- Merge Sort execution time is measured for multiple parcel counts.
- 0/1 Knapsack execution time is compared across the same dataset sizes.
- Dijkstra's execution time is measured on the delivery graph.

The generated performance chart provides a visual comparison of algorithm execution times.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| 🐍 Python | Core programming language |
| 🎨 Streamlit | Interactive web dashboard |
| 🐼 Pandas | Data handling and analysis |
| 📊 Matplotlib | Performance visualization |
| 🕸️ NetworkX | Graph-related support |

## 📂 Project Structure

```text
Smart-Courier-Planning-System/
│
├── main.py
├── data.py
├── sorting.py
├── knapsack.py
├── graph.py
├── route_planning.py
├── performance.py
├── performance_chart.png
├── problem_design.md
├── test_data.py
├── .gitignore
└── README.md
```

## 🚀 Getting Started

Follow these steps to run the project locally.

**1. Install dependencies**

```bash
pip install streamlit pandas matplotlib networkx
```

**2. Launch the application**

```bash
streamlit run main.py
```

The interactive dashboard will open in your browser.

## 🎯 Project Objectives

- Apply fundamental ADA concepts to a real-world inspired problem.
- Demonstrate sorting and dynamic programming techniques.
- Model delivery locations using weighted graphs.
- Implement shortest-path and approximate route-planning algorithms.
- Evaluate algorithm performance through experimental analysis.

## ⚠️ Limitations

- Uses a predefined sample dataset.
- Does not include live GPS tracking or real-time traffic data.
- Nearest Neighbor TSP provides an approximate route, not a guaranteed globally optimal route.

## 🏁 Conclusion

The Smart Courier Planning System demonstrates the practical application of algorithmic problem-solving in courier operations.

By integrating multiple algorithm design techniques into one interactive application, the project highlights how computational methods can support parcel prioritization, package optimization, and delivery route planning.

---

<div align="center">

### 💡 Smart Algorithms. Smarter Deliveries. 🚚

**Developed as an ADA Capstone Project**

*Academic Project | Smart Courier*

</div>
