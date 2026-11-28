
# CourierX - Sample Dataset
# ADA Capstone Project

# Parcel Information
parcels = [
    {
        "id": "P101",
        "destination": "A",
        "weight": 10,
        "value": 100,
        "deadline": 2,
        "priority": 1
    },
    {
        "id": "P102",
        "destination": "B",
        "weight": 20,
        "value": 200,
        "deadline": 1,
        "priority": 2
    },
    {
        "id": "P103",
        "destination": "C",
        "weight": 15,
        "value": 150,
        "deadline": 3,
        "priority": 1
    },
    {
        "id": "P104",
        "destination": "D",
        "weight": 25,
        "value": 300,
        "deadline": 2,
        "priority": 3
    },
    {
        "id": "P105",
        "destination": "E",
        "weight": 30,
        "value": 250,
        "deadline": 4,
        "priority": 2
    }
]

# Delivery Location Graph
# Each edge represents distance in kilometers

delivery_graph = {
    "Warehouse": {
        "A": 4,
        "B": 6,
        "C": 8
    },
    "A": {
        "Warehouse": 4,
        "B": 3,
        "D": 5
    },
    "B": {
        "Warehouse": 6,
        "A": 3,
        "C": 2,
        "E": 7
    },
    "C": {
        "Warehouse": 8,
        "B": 2,
        "D": 4
    },
    "D": {
        "A": 5,
        "C": 4,
        "E": 3
    },
    "E": {
        "B": 7,
        "D": 3
    }
}

# Vehicle capacity in kilograms
vehicle_capacity = 60
