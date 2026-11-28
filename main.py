
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from data import parcels, delivery_graph, vehicle_capacity
from sorting import merge_sort
from knapsack import knapsack
from graph import dijkstra
from route_planning import nearest_neighbour_route


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="CourierX",
    page_icon="📦",
    layout="wide"
)


# =====================================
# CUSTOM STYLING
# =====================================

st.markdown("""
<style>
.main {
    background-color: #f8f9fc;
}

h1 {
    color: #243b64;
}

h2, h3 {
    color: #34495e;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# ALGORITHM PROCESSING
# =====================================

# Sort parcels using Merge Sort
sorted_parcels = merge_sort(parcels.copy())

# Run 0/1 Knapsack
# Return order: selected parcels, maximum value, DP table
knapsack_result = knapsack(parcels, vehicle_capacity)

selected_parcels = knapsack_result[0]
max_value = knapsack_result[1]
dp_table = knapsack_result[2]

# Calculate selected weight
total_weight = sum(
    parcel["weight"] for parcel in selected_parcels
)


# =====================================
# SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("📦 CourierX")

st.sidebar.caption(
    "Intelligent Courier Planning System"
)

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Parcel Management",
        "Package Optimization",
        "Route Planning",
        "Performance Analysis"
    ]
)


# =====================================
# 1. DASHBOARD
# =====================================

if page == "Dashboard":

    st.title("📦 CourierX")

    st.subheader(
        "Intelligent Courier Planning System"
    )

    st.write(
        "An algorithm-based courier planning system "
        "for parcel prioritization, package optimization "
        "and shortest delivery route planning."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Parcels",
        len(parcels)
    )

    col2.metric(
        "Vehicle Capacity",
        f"{vehicle_capacity} kg"
    )

    col3.metric(
        "Selected Parcels",
        len(selected_parcels)
    )

    st.divider()

    st.subheader("Project Modules")

    col1, col2 = st.columns(2)

    with col1:

        st.info(
            "📋 **Parcel Prioritization**\n\n"
            "Merge Sort based on deadline and priority."
        )

        st.info(
            "📦 **Package Optimization**\n\n"
            "Dynamic Programming using 0/1 Knapsack."
        )

    with col2:

        st.info(
            "🗺️ **Route Planning**\n\n"
            "Dijkstra's shortest path and "
            "Nearest Neighbour TSP."
        )

        st.info(
            "📊 **Performance Analysis**\n\n"
            "Execution-time comparison of algorithms."
        )


# =====================================
# 2. PARCEL MANAGEMENT
# =====================================

elif page == "Parcel Management":

    st.title("📋 Parcel Management")

    st.write("All available courier parcels.")

    df = pd.DataFrame(parcels)

    st.dataframe(
        df,
        use_container_width=True
    )

    st.subheader("Sorted Parcels")

    sorted_df = pd.DataFrame(sorted_parcels)

    st.dataframe(
        sorted_df,
        use_container_width=True
    )

    st.success(
        "Parcels sorted successfully using Merge Sort."
    )


# =====================================
# 3. PACKAGE OPTIMIZATION
# =====================================

elif page == "Package Optimization":

    st.title("📦 Package Optimization")

    st.write(
        "Optimal parcel selection using 0/1 Knapsack."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Vehicle Capacity",
        f"{vehicle_capacity} kg"
    )

    col2.metric(
        "Selected Weight",
        f"{total_weight} kg"
    )

    col3.metric(
        "Maximum Value",
        int(max_value)
    )

    st.subheader("Selected Parcels")

    selected_df = pd.DataFrame(selected_parcels)

    st.dataframe(
        selected_df,
        use_container_width=True
    )

    st.subheader("Optimization Result")

    st.write(
        f"Total selected parcel weight: {total_weight} kg"
    )

    st.write(
        f"Maximum total parcel value: {max_value}"
    )

    if total_weight <= vehicle_capacity:
        st.success(
            "Package optimization completed successfully!"
        )
    else:
        st.error(
            "Selected parcel weight exceeds vehicle capacity."
        )


# =====================================
# 4. ROUTE PLANNING
# =====================================

elif page == "Route Planning":

    st.title("🗺️ Route Planning")

    st.write(
        "Shortest delivery route using graph algorithms."
    )

    start = "Warehouse"

    destinations = list(
        dict.fromkeys(
            parcel["destination"]
            for parcel in selected_parcels
        )
    )

    route, full_route, distance = nearest_neighbour_route(
        delivery_graph,
        start,
        destinations
    )

    st.subheader("Optimized Delivery Order")

    st.write(" → ".join(route))

    st.metric(
        "Total Route Distance",
        f"{distance} km"
    )

    st.subheader("Actual Road Path")

    st.write(" → ".join(full_route))

    st.divider()

    st.subheader("Shortest Distances from Warehouse")

    distances, previous = dijkstra(
        delivery_graph,
        "Warehouse"
    )

    distance_df = pd.DataFrame([
        {
            "Destination": location,
            "Distance (km)": value
        }
        for location, value in distances.items()
        if location != "Warehouse"
    ])

    st.dataframe(
        distance_df,
        use_container_width=True
    )


# =====================================
# 5. PERFORMANCE ANALYSIS
# =====================================

elif page == "Performance Analysis":

    st.title("📊 Performance Analysis")

    st.write(
        "Execution-time comparison of Merge Sort "
        "and 0/1 Knapsack."
    )

    try:

        image = plt.imread("performance_chart.png")

        fig, ax = plt.subplots(figsize=(10, 5))

        ax.imshow(image)
        ax.axis("off")

        st.pyplot(fig)

        plt.close(fig)

    except FileNotFoundError:

        st.warning(
            "Performance chart not found. "
            "Run python performance.py first."
        )

    st.subheader("Algorithm Complexity")

    complexity_data = {
        "Algorithm": [
            "Merge Sort",
            "0/1 Knapsack",
            "Dijkstra",
            "Nearest Neighbour TSP"
        ],

        "Time Complexity": [
            "O(n log n)",
            "O(n × W)",
            "O((V + E) log V)",
            "O(k²) after preprocessing"
        ]
    }

    st.table(
        pd.DataFrame(complexity_data)
    )


# =====================================
# FOOTER
# =====================================

st.sidebar.divider()

st.sidebar.caption(
    "CourierX | ADA Project 2026"
)

