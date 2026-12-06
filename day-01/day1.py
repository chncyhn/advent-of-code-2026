import sys
import math
from collections import Counter


def read_input(path):
    with open(path) as fd:
        return list(map(int, fd.readlines()))


if __name__ == "__main__":
    ids = read_input(sys.argv[1])

    cnts = list(Counter(ids).items())
    cnts.sort(key=lambda x: x[1])

    most_commons = cnts[-3:]
    least_commons = cnts[:3]

    multiply = lambda arr: math.prod([x[0] for x in arr])
    print(f"Part 1: {multiply(most_commons)}")
    print(f"Part 2: {multiply(least_commons)}")
