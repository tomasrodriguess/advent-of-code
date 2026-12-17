
import math
# with open("resources\\input.txt", encoding='utf-8') as file:
with open("2026\\day06\\resources\\input.txt", encoding='utf-8') as file:
    connections = [line.strip() for line in file.readlines()]

    def build_graph(connections):
        graph = {}

        for connection in connections:
            light, neighbors = connection.split("-")

            if light not in graph:
                graph[light] = set()

            for neighbor in neighbors.split(","):
                graph[light].add(neighbor)

                if neighbor not in graph:
                    graph[neighbor] = set()

                graph[neighbor].add(light)

        return {node: list(neighbors) for node, neighbors in graph.items()}


    def find_corner(graph):
        for node, neighbors in graph.items():
            if len(neighbors) == 2:
                return node, neighbors

    def find_common_neighbor(neighbors_a, neighbors_b):
        for node in neighbors_a:
            if node in neighbors_b:
                return node

    def navigate_to_edge_center(graph, half):
        corner_node, corner_neighbors = find_corner(graph)

        current_node = corner_neighbors[0]
        side_node = corner_neighbors[1]

        graph[current_node].remove(corner_node)
        graph[side_node].remove(corner_node)

        counter = 1

        while counter < half:
            previous_node = current_node

            common_node = find_common_neighbor(
                graph[current_node],
                graph[side_node]
            )

            a, b = graph[current_node]

            current_node = b if a == common_node else a
            side_node = common_node

            graph[current_node].remove(previous_node)

            counter += 1

        return previous_node, current_node, side_node


    def initialize_inward_navigation(
        graph, previous_node, current_node, side_node
    ):
        left_node = previous_node
        previous_node = current_node

        common_node = find_common_neighbor(
            graph[current_node],
            graph[side_node]
        )

        a, b = graph[current_node]

        right_node = b if a == common_node else a
        current_node = common_node

        graph[current_node].remove(previous_node)

        return left_node, current_node, right_node


    def navigate_to_grid_center(
        graph, left_node, current_node, right_node, half
    ):
        counter = 1

        while counter < half:
            previous_node = current_node

            left_node = find_common_neighbor(
                graph[current_node],
                graph[left_node]
            )

            right_node = find_common_neighbor(
                graph[current_node],
                graph[right_node]
            )

            graph[current_node].remove(left_node)
            graph[current_node].remove(right_node)

            current_node = graph[current_node][0]

            graph[current_node].remove(previous_node)

            counter += 1

        return current_node

    def expand_neighours(node):
        return node[1]

    graph = build_graph(connections)

    size = int(math.sqrt(len(graph)))
    half = size // 2
    matrix = [[None for _ in range(size)] for _ in range(size)]

    def find_corner(graph):
            for node, neighbors in graph.items():
                if len(neighbors) == 2:
                    return node, neighbors

    def get_neighbours(node):
        return [x for x in graph[node] if x not in coordinates]
    def set_square_coordinates(coordinates, matrix, main_node, side_node, i, j, steps, di, dj):
        for step in range(steps):
            if main_node not in coordinates:
                matrix[i][j] = main_node
                coordinates[main_node] = (i, j)

            side_i = i + dj - di
            side_j = j - di - dj

            if side_node not in coordinates:
                matrix[side_i][side_j] = side_node
                coordinates[side_node] = (side_i, side_j)

            if step == steps - 1:
                break

            side_node = find_common_neighbor(get_neighbours(main_node),get_neighbours(side_node))

            main_node = [x for x in get_neighbours(main_node) if x != side_node][0]
            # candidates = [
            #     x for x in get_neighbours(main_node)
            #     if x != side_node
            # ]

            # if not candidates:
            #     print("Position:", (i, j))
            #     print("Direction:", (di, dj))
            #     print("Step:", step, "/", steps - 1)
            #     print("Main node:", main_node)
            #     print("Side node:", side_node)
            #     print("All neighbours:", graph[main_node])
            #     print("Available neighbours:", get_neighbours(main_node))
            #     print("Filled nodes:", len(coordinates))
            #     raise RuntimeError("No available main node")

            # main_node = candidates[0]
            i += di
            j += dj

        return main_node, side_node, i, j

    def rotate_navigation(main_node, side_node,i,j,di, dj):
        main_node  = find_common_neighbor(get_neighbours(main_node),get_neighbours(side_node))
        i += di
        j += dj
        matrix[i][j] = main_node
        coordinates[main_node] = (i, j)
        main_node = get_neighbours(main_node)[0]
        i += di
        j += dj
        matrix[i][j] = main_node
        coordinates[main_node] = (i, j)

        return main_node,i,j

    corner, neighbors = find_corner(graph)

    matrix[0][0] = corner
    coordinates = {corner: (0, 0)}

    main_node = neighbors[0]
    side_node = neighbors[1]

    i, j = 0, 1
    di, dj = 0, 1

    top = 0
    bottom = size - 1
    left = 0
    right = size - 1

    rotations = 0
    center = (half, half)
    while (i, j) != center:

        if (di, dj) == (0, 1):
            steps = right - j + 1

        elif (di, dj) == (1, 0):
            steps = bottom - i + 1

        elif (di, dj) == (0, -1):
            steps = j - left + 1

        else:
            steps = i - top + 1

        main_node, side_node, i, j = set_square_coordinates(
            coordinates, matrix, main_node, side_node,
            i, j, steps, di, dj
        )

        if (i, j) == center:
            break

        if (di, dj) == (0, 1):
            top += 2

        elif (di, dj) == (1, 0):
            right -= 2

        elif (di, dj) == (0, -1):
            bottom -= 2

        else:
            left += 2

        di, dj = dj, -di

        main_node, i, j = rotate_navigation(
            main_node, side_node, i, j, di, dj
        )

    def subtract(a, b):
        return a[0] - b[0], a[1] - b[1]


    def add(a, b):
        return a[0] + b[0], a[1] + b[1]


    def find_absolute_coordinates(coordinates, node):

        p1 = coordinates["1"]
        p2 = coordinates["2"]
        p3 = coordinates["3"]

        a1 = (47, 30)
        a2 = (29, 59)
        a3 = (56, 35)

        v12 = subtract(p2, p1)
        v13 = subtract(p3, p1)

        a12 = subtract(a2, a1)
        a13 = subtract(a3, a1)

        transformations = [
            lambda x, y: (x, y),
            lambda x, y: (-y, x),
            lambda x, y: (-x, -y),
            lambda x, y: (y, -x),
            lambda x, y: (-x, y),
            lambda x, y: (-y, -x),
            lambda x, y: (x, -y),
            lambda x, y: (y, x),
        ]

        for transform in transformations:

            if transform(*v12) == a12 and transform(*v13) == a13:

                relative = subtract(coordinates[node], p1)
                absolute = add(a1, transform(*relative))

                return absolute

        raise ValueError("No valid grid orientation found")


    result = find_absolute_coordinates(coordinates, "2026")

    print(f"{result[0]},{result[1]}")