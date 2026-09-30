from math import radians, sin, cos, sqrt, atan2


def haversine(lat1, lon1, lat2, lon2):

    R = 6371

    lat1 = radians(lat1)
    lon1 = radians(lon1)

    lat2 = radians(lat2)
    lon2 = radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return R * c


def create_distance_matrix(places):

    n = len(places)

    distance_matrix = [[0] * n for _ in range(n)]

    for i in range(n):

        for j in range(n):

            if i == j:
                continue

            distance_matrix[i][j] = haversine(
                places[i].lat,
                places[i].lon,
                places[j].lat,
                places[j].lon
            )
    print("Distance Matrix:")

    for row in distance_matrix:
        print(row)

    return distance_matrix

