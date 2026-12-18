
import re
from fractions import Fraction
# with open("resources\\input.txt", encoding='utf-8') as file:
with open("2026\\day07\\resources\\input.txt", encoding='utf-8') as file:
    instructions = [line.strip() for line in file.readlines()]


    locations = {}
    equations = []


    def add_location(target):
        if target not in locations:
            locations[target] = len(locations)


    def set_absolute(target, x, y):
        add_location(target)

        equations.append((
            [(target, 1)],
            int(x),
            int(y)
        ))


    def set_relative_to(target, x, y, ref):
        add_location(target)
        add_location(ref)

        equations.append((
            [(target, 1), (ref, -1)],
            int(x),
            int(y)
        ))


    def set_in_the_middle(target, ref1, ref2):
        add_location(target)
        add_location(ref1)
        add_location(ref2)

        equations.append((
            [(target, 2), (ref1, -1), (ref2, -1)],
            0,
            0
        ))


    for instruction in instructions:

        if match := re.fullmatch(
            r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)",
            instruction
        ):
            target, ref1, ref2 = match.groups()
            set_in_the_middle(target, ref1, ref2)

        elif match := re.fullmatch(
            r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)",
            instruction
        ):
            target, x, y, ref = match.groups()
            set_relative_to(target, x, y, ref)

        elif match := re.fullmatch(
            r"([A-Z]+) is at ([+-]?\d+),([+-]?\d+)",
            instruction
        ):
            target, x, y = match.groups()
            set_absolute(target, x, y)


    def build_matrix():
        size = len(locations)
        matrix = []

        for coefficients, x, y in equations:
            row = [Fraction(0)] * (size + 2)

            for target, coefficient in coefficients:
                row[locations[target]] += coefficient

            row[-2] = Fraction(x)
            row[-1] = Fraction(y)

            matrix.append(row)

        return matrix


    def gaussian_elimination(matrix):
        rows = len(matrix)
        cols = len(locations)

        pivot_row = 0

        for col in range(cols):

            pivot = next(
                (
                    row for row in range(pivot_row, rows)
                    if matrix[row][col] != 0
                ),
                None
            )

            if pivot is None:
                continue

            matrix[pivot_row], matrix[pivot] = (
                matrix[pivot],
                matrix[pivot_row]
            )

            divisor = matrix[pivot_row][col]

            matrix[pivot_row] = [
                value / divisor
                for value in matrix[pivot_row]
            ]

            for row in range(rows):

                if row == pivot_row:
                    continue

                factor = matrix[row][col]

                if factor == 0:
                    continue

                matrix[row] = [
                    current - factor * reference
                    for current, reference in zip(
                        matrix[row],
                        matrix[pivot_row]
                    )
                ]

            pivot_row += 1

            if pivot_row == rows:
                break

        return matrix


    def find_coordinates(matrix):
        data = {}
        size = len(locations)

        reverse_locations = {
            index: name
            for name, index in locations.items()
        }

        for row in matrix:

            non_zero = [
                col for col in range(size)
                if row[col] != 0
            ]

            if not non_zero:
                if row[-2] != 0 or row[-1] != 0:
                    raise ValueError("Inconsistent equations")
                continue

            if len(non_zero) == 1:
                col = non_zero[0]
                target = reverse_locations[col]

                data[target] = (
                    row[-2] / row[col],
                    row[-1] / row[col]
                )

        return data


    matrix = build_matrix()
    matrix = gaussian_elimination(matrix)
    data = find_coordinates(matrix)


    def print_result(target):
        if target in data:
            x, y = data[target]
            print(f"{target}: {x},{y}")
        else:
            print(f"{target} not found")


    print_result("SHOVEL")
    print_result("X")