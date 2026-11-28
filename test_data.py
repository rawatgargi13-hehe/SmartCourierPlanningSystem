from data import parcels, delivery_graph, vehicle_capacity

print("COURIERX DATASET")
print("-------------------------")

print("Total Parcels:", len(parcels))
print("Vehicle Capacity:", vehicle_capacity, "kg")

print("\nParcel Details:")

for parcel in parcels:
    print(parcel)

print("\nDelivery Locations:")
print(list(delivery_graph.keys()))