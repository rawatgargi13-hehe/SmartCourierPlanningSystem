
# CourierX - Merge Sort Algorithm
# Sort parcels by:
# 1. Earliest delivery deadline
# 2. Highest priority when deadlines are equal

def merge_sort(parcels):

    # Base condition
    if len(parcels) <= 1:
        return parcels

    # Divide the list into two halves
    mid = len(parcels) // 2

    left = merge_sort(parcels[:mid])
    right = merge_sort(parcels[mid:])

    return merge(left, right)


def merge(left, right):

    result = []
    i = 0
    j = 0

    # Compare elements and merge in sorted order
    while i < len(left) and j < len(right):

        left_key = (left[i]["deadline"], -left[i]["priority"])
        right_key = (right[j]["deadline"], -right[j]["priority"])

        if left_key <= right_key:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    # Add remaining elements
    result.extend(left[i:])
    result.extend(right[j:])

    return result


# Test the algorithm
if __name__ == "__main__":

    from data import parcels

    sorted_parcels = merge_sort(parcels)

    print("\n===== COURIERX MERGE SORT =====")
    print("Sorted Parcels by Deadline and Priority:\n")

    for parcel in sorted_parcels:
        print(
            parcel["id"],
            "| Deadline:", parcel["deadline"],
            "| Priority:", parcel["priority"]
        )
