
# =====================================================
# CourierX - Intelligent Courier Planning System
# Algorithm: 0/1 Knapsack using Dynamic Programming
# =====================================================

def knapsack(parcels, capacity):

    n = len(parcels)

    # Step 1: Create DP table
    dp = [
        [0 for _ in range(capacity + 1)]
        for _ in range(n + 1)
    ]

    # Step 2: Fill the DP table
    for i in range(1, n + 1):

        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for w in range(capacity + 1):

            if weight <= w:

                # Include or exclude the parcel
                dp[i][w] = max(
                    dp[i - 1][w],
                    value + dp[i - 1][w - weight]
                )

            else:

                # Exclude the parcel
                dp[i][w] = dp[i - 1][w]

    # Step 3: Backtrack to find selected parcels
    selected = []
    w = capacity

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:

            selected.append(parcels[i - 1])

            w -= parcels[i - 1]["weight"]

    selected.reverse()

    return selected, dp[n][capacity], dp


# =====================================================
# Main Program
# =====================================================

if __name__ == "__main__":

    from data import parcels, vehicle_capacity

    selected, total_value, dp_table = knapsack(
        parcels,
        vehicle_capacity
    )

    # Calculate total weight
    total_weight = sum(
        parcel["weight"] for parcel in selected
    )

    # Display results
    print("\n===================================")
    print("       COURIERX KNAPSACK")
    print("===================================")

    print("\nSelected Parcels:")

    for parcel in selected:

        print(
            parcel["id"],
            "| Weight:", parcel["weight"], "kg",
            "| Value:", parcel["value"]
        )

    print("\n-----------------------------------")

    print("Total Weight:", total_weight, "kg")
    print("Vehicle Capacity:", vehicle_capacity, "kg")
    print("Remaining Capacity:",
          vehicle_capacity - total_weight, "kg")

    print("Maximum Total Value:", total_value)

    print("\n===================================")
    print("          DP TABLE")
    print("===================================")

    for row in dp_table:
        print(row)

    print("\n===================================")
    print("       ALGORITHM ANALYSIS")
    print("===================================")

    print("Algorithm: 0/1 Knapsack")
    print("Technique: Dynamic Programming")
    print("Time Complexity: O(n * W)")
    print("Space Complexity: O(n * W)")
