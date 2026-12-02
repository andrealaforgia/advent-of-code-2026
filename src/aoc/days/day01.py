import math
from collections import Counter


def part1(puzzle_input: str) -> int:
    counts = Counter(map(int, puzzle_input.splitlines()))
    most_common = sorted(counts, key=counts.get, reverse=True)[:3]
    return math.prod(most_common)


def part2(puzzle_input: str) -> int:
    counts = Counter(map(int, puzzle_input.splitlines()))
    least_common = sorted(counts, key=counts.get)[:3]
    return math.prod(least_common)
