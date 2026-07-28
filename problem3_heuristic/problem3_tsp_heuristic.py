# Filename: problem3_tsp_heuristic.py
# Author: TODO (add your name here)
# Problem: Travelling Salesman Problem using Nearest Neighbour Heuristic
# Category: Heuristic
#
# TODO: implement manually, no built-in libraries
#
# What needs to be done:
# - Prompt the user for a set of city coordinates (console input), e.g.
#   in the format "x1,y1 x2,y2 x3,y3 ...".
# - Compute the distance between every pair of cities (e.g. Euclidean
#   distance) and build a distance matrix.
# - Implement the Nearest Neighbour heuristic:
#     - Start at a chosen city and mark it visited.
#     - Repeatedly move to the closest unvisited city until all cities
#       have been visited.
#     - Return to the starting city to complete the tour.
# - Calculate the total length of the resulting tour.
# - Display the order in which cities are visited and the total tour
#   length.
# - Note in the output/report that this heuristic does not guarantee the
#   optimal tour, only a good one found efficiently.
# - Handle invalid input (e.g. fewer than 2 cities, malformed coordinates).
