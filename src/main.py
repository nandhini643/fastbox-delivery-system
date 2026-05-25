import json
import math


with open("data/base_case.json", "r") as file:
    data = json.load(file)


warehouses = data["warehouses"]
agents = data["agents"]
packages = data["packages"]


def calculate_distance(point1, point2):

    x1, y1 = point1
    x2, y2 = point2

    distance = math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

    return round(distance, 2)


# Agent Report
agent_report = {}

for agent in agents:

    agent_report[agent["id"]] = {
        "total_distance": 0,
        "packages_delivered": 0
    }


# Process Every Package
for package in packages:

    print("\nProcessing Package:", package["id"])

    warehouse_id = package["warehouse_id"]

    warehouse_location = None

    # Find warehouse location
    for warehouse in warehouses:

        if warehouse["id"] == warehouse_id:

            warehouse_location = warehouse["location"]


    nearest_agent = None
    minimum_distance = float("inf")


    # Find nearest agent
    for agent in agents:

        distance = calculate_distance(
            agent["location"],
            warehouse_location
        )

        if distance < minimum_distance:

            minimum_distance = distance
            nearest_agent = agent


    print("Nearest Agent:", nearest_agent["id"])


    # Warehouse to destination distance
    delivery_distance = calculate_distance(
        warehouse_location,
        package["destination"]
    )


    # Total travel distance
    total_trip_distance = minimum_distance + delivery_distance


    # Update report
    agent_report[nearest_agent["id"]]["total_distance"] += total_trip_distance

    agent_report[nearest_agent["id"]]["packages_delivered"] += 1


# Final Report
print("\nFINAL REPORT\n")

for agent_id, report in agent_report.items():

    print(agent_id, "->", report)

with open("output/report.json", "w") as file:

    json.dump(agent_report, file, indent=4)