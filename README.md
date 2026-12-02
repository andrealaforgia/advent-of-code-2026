# Advent of Code 2026

Python solutions for [Advent of Code 2026](https://adventofcode.com/2026), managed with [uv](https://docs.astral.sh/uv/).

## Setup

```sh
uv sync
```

## Usage

Save your puzzle input as `inputs/dayNN.txt` (git-ignored), then:

```sh
uv run aoc 1          # run day 1
uv run pytest         # run tests
uv run ruff check     # lint
uv run ruff format    # format
```

## Adding a day

1. Create `src/aoc/days/dayNN.py` with `part1(puzzle_input: str)` and `part2(puzzle_input: str)`.
2. Create `tests/test_dayNN.py` using the example from the puzzle text.
3. Save the input to `inputs/dayNN.txt`.
