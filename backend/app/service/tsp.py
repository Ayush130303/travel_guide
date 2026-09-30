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
        valid = True

        for i in range(n - 1):

            distance = distance_matrix[route[i]][route[i + 1]]

            # Skip route if ORS could not calculate this connection
            if distance is None:
                valid = False
                break

            total_distance += distance

        if valid and total_distance < min_distance:
            min_distance = total_distance
            best_route = route

    if best_route is None:
        raise ValueError(
            "No valid route found. "
            "One or more locations are unreachable."
        )

    return list(best_route), min_distance