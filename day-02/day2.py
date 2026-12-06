import sys
from collections import Counter

PATTERN = "roygbv"


def dist(u, v):
    i = PATTERN.index(u)
    j = PATTERN.index(v)
    j = j if j > i else j + len(PATTERN)
    return j - i


def read_input(path):
    with open(path) as fd:
        return fd.read().strip()


def part_1(program):
    ret = 0
    prev = "r"
    for p in program:
        ret += dist(prev, p)
        prev = p
    return ret


def part_2(program):
    cntr = Counter(program)
    ret = 0
    prev = "r"
    while cntr:
        nxt = max(cntr.keys(), key=lambda x: dist(prev, x))
        cntr[nxt] -= 1
        if cntr[nxt] == 0:
            del cntr[nxt]
        ret += dist(prev, nxt)
        prev = nxt
    return ret


if __name__ == "__main__":
    program = read_input(sys.argv[1])

    print(f"Part 1: {part_1(program)}")
    print(f"Part 2: {part_2(program)}")
