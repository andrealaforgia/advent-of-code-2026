"""Advent of Code 2026 solutions."""

import argparse
import importlib
import sys
from pathlib import Path

INPUTS_DIR = Path(__file__).resolve().parents[2] / "inputs"


def read_input(day: int) -> str:
    return (INPUTS_DIR / f"day{day:02d}.txt").read_text().rstrip("\n")


def main() -> None:
    parser = argparse.ArgumentParser(prog="aoc", description=__doc__)
    parser.add_argument("day", type=int, choices=range(1, 26), metavar="DAY")
    args = parser.parse_args()

    try:
        solution = importlib.import_module(f"aoc.days.day{args.day:02d}")
    except ModuleNotFoundError:
        sys.exit(f"No solution yet for day {args.day}")

    try:
        puzzle_input = read_input(args.day)
    except FileNotFoundError as error:
        sys.exit(f"Missing puzzle input: {error.filename}")

    print(f"Part 1: {solution.part1(puzzle_input)}")
    print(f"Part 2: {solution.part2(puzzle_input)}")
