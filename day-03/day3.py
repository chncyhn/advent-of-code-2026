import sys
from itertools import product


def read_input(path):
    with open(path) as fd:
        return [l.strip() for l in fd.readlines()]


def in_bounds(grid, i, j):
    return 0 <= i < len(grid) and 0 <= j < len(grid[0])


def is_square_coords(grid, coords):
    return all(in_bounds(grid, u, v) for u, v in coords) and all(
        grid[u][v] == "#" for u, v in coords
    )


def is_square(grid, i, j, w):
    coords = [(i, j), (i + w, j), (i, j + w), (i + w, j + w)]
    return is_square_coords(grid, coords)


def cnt_squares_starting_at(grid, i, j, w):
    vectors = [(x, w - x) for x in range(w + 1)]

    def add(c1, c2):
        return (c1[0] + c2[0], c1[1] + c2[1])

    def rotate(vector):
        return (vector[1], -vector[0])

    def generate_coords(s, vector):
        coords = [s]
        for _ in range(3):
            vector = rotate(vector)
            coords.append(add(coords[-1], vector))
        return coords

    ret = set()
    for v in vectors:
        coords = generate_coords((i, j), v)
        if is_square_coords(grid, coords):
            ret.add(frozenset(coords))

    return ret


if __name__ == "__main__":
    grid = read_input(sys.argv[1])

    part_1 = 0
    part_2 = set()
    rows, cols = len(grid), len(grid[0])
    for i, j in product(range(rows), range(cols)):
        if grid[i][j] != "#":
            continue
        for w in range(1, max(rows, cols)):
            if is_square(grid, i, j, w):
                part_1 += 1
            part_2 |= cnt_squares_starting_at(grid, i, j, w)

    print(f"Part 1: {part_1}")
    print(f"Part 2: {len(part_2)}")
