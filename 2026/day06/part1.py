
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


    graph = build_graph(connections)

    size = int(math.sqrt(len(graph)))
    half = size // 2

    previous_node, current_node, side_node = navigate_to_edge_center(graph, half)

    left_node, current_node, right_node = initialize_inward_navigation(graph, previous_node, current_node, side_node)

    print(navigate_to_grid_center(graph, left_node, current_node, right_node, half))
