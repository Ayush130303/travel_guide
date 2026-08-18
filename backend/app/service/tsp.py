from itertools import permutations


def tsp(distance_matrix):

    n = len(distance_matrix)

    if n <= 1:
        return [0], 0

    start = 0
    best_route = None
    min_distance = float("inf")

    for perm in permutations(range(1, n)):

        route = (start,) + perm

        total_distance = 0

        for i in range(n - 1):
            total_distance += distance_matrix[route[i]][route[i + 1]]

        if total_distance < min_distance:
            min_distance = total_distance
            best_route = route

    return list(best_route), min_distance