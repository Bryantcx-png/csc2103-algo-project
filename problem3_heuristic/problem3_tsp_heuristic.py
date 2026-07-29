# Filename: problem3_tsp_heuristic.py
# Author: Wong Ming Ze
# Problem: Travelling Salesman Problem using Nearest Neighbour Heuristic
# Category: Heuristic
#
# The core algorithm (nearest-neighbour tour construction) is implemented
# manually. math.sqrt is used only for basic arithmetic (distance),
# not as a library solver.

import math


def parse_cities(raw_text):
    """
    Parse a string like 'x1,y1 x2,y2 x3,y3' into a list of (x, y) tuples.
    Raises ValueError with a clear message if the input is malformed.
    """
    raw_text = raw_text.strip()
    if not raw_text:
        raise ValueError("No coordinates entered.")

    tokens = raw_text.split()
    cities = []
    for i, token in enumerate(tokens, start=1):
        parts = token.split(",")
        if len(parts) != 2:
            raise ValueError(
                f"City {i} ('{token}') is not in 'x,y' format."
            )
        try:
            x, y = float(parts[0]), float(parts[1])
        except ValueError:
            raise ValueError(
                f"City {i} ('{token}') has non-numeric coordinates."
            )
        cities.append((x, y))

    if len(cities) < 2:
        raise ValueError("At least 2 cities are required to build a tour.")

    return cities


def euclidean_distance(city_a, city_b):
    """Straight-line distance between two (x, y) points."""
    dx = city_a[0] - city_b[0]
    dy = city_a[1] - city_b[1]
    return math.sqrt(dx * dx + dy * dy)


def nearest_neighbour_tour(cities, start_index=0):
    """
    Manually implements the Nearest Neighbour heuristic:
      1. Start at start_index, mark it visited.
      2. Repeatedly move to the closest unvisited city.
      3. Once every city has been visited, return to the start.

    Returns (tour, leg_distances, total_distance):
      tour           -> list of city indices in visiting order, ending
                         back at start_index
      leg_distances  -> distance travelled on each leg of the tour
      total_distance -> total length of the closed tour
    """
    n = len(cities)
    visited = [False] * n
    visited[start_index] = True

    tour = [start_index]
    leg_distances = []
    current = start_index

    for _ in range(n - 1):
        nearest_city = None
        nearest_dist = float("inf")

        # Greedy step: scan every unvisited city, keep the closest one.
        for candidate in range(n):
            if not visited[candidate]:
                dist = euclidean_distance(cities[current], cities[candidate])
                if dist < nearest_dist:
                    nearest_dist = dist
                    nearest_city = candidate

        visited[nearest_city] = True
        tour.append(nearest_city)
        leg_distances.append(nearest_dist)
        current = nearest_city

    # Close the loop: return to the starting city.
    closing_dist = euclidean_distance(cities[current], cities[start_index])
    tour.append(start_index)
    leg_distances.append(closing_dist)

    total_distance = sum(leg_distances)
    return tour, leg_distances, total_distance


def print_tour(cities, tour, leg_distances, total_distance):
    print("\nCities entered:")
    for idx, (x, y) in enumerate(cities):
        print(f"  City {idx}: ({x}, {y})")

    print("\nTour order (Nearest Neighbour heuristic):")
    print("  " + " -> ".join(f"City {c}" for c in tour))

    print("\nLeg-by-leg distances:")
    for i in range(len(leg_distances)):
        from_city = tour[i]
        to_city = tour[i + 1]
        print(f"  City {from_city} -> City {to_city}: {leg_distances[i]:.2f}")

    print(f"\nTotal tour length: {total_distance:.2f}")
    print(
        "\nNote: this heuristic does NOT guarantee the optimal tour. "
        "It builds a good solution quickly by always picking the "
        "nearest unvisited city at each step."
    )


def main():
    print("=== Travelling Salesman Problem: Nearest Neighbour Heuristic ===")
    print("Enter city coordinates as: x1,y1 x2,y2 x3,y3 ...")

    while True:
        raw_text = input("Enter city coordinates: ")
        try:
            cities = parse_cities(raw_text)
            break
        except ValueError as e:
            print(f"Invalid input: {e} Please try again.")

    start_index = 0
    if len(cities) > 1:
        raw_start = input(
            f"Enter starting city index (0 to {len(cities) - 1}, "
            f"default 0): "
        ).strip()
        if raw_start:
            try:
                candidate = int(raw_start)
                if 0 <= candidate < len(cities):
                    start_index = candidate
                else:
                    print("Index out of range, using 0 instead.")
            except ValueError:
                print("Not a valid integer, using 0 instead.")

    tour, leg_distances, total_distance = nearest_neighbour_tour(
        cities, start_index
    )
    print_tour(cities, tour, leg_distances, total_distance)


if __name__ == "__main__":
    main()