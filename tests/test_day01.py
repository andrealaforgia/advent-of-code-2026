from pathlib import Path

from aoc.days.day01 import part1, part2

TESTS_DIR = Path(__file__).parent
SAMPLE_INPUT = (TESTS_DIR / "sample_input.txt").read_text()
INPUT = (TESTS_DIR / "input.txt").read_text()


def test_part1_multiplies_three_most_common_ids_in_sample_input():
    assert part1(SAMPLE_INPUT) == 76 * 57 * 43  # 186276


def test_part2_multiplies_three_least_common_ids_in_sample_input():
    assert part2(SAMPLE_INPUT) == 55 * 45 * 78  # 193050


def test_part1_multiplies_three_most_common_ids_in_puzzle_input():
    assert part1(INPUT) == 943 * 496 * 122  # 57062816


def test_part2_multiplies_three_least_common_ids_in_puzzle_input():
    assert part2(INPUT) == 279 * 926 * 631  # 163021374
