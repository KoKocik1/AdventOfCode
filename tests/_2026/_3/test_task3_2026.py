"""Tests for _2026/_3/main.py functions."""

import pytest
from _2026._3.main import part1, part2


ONE_SQUARE_MAPS = [
    """#...#
.....
.....
.....
#...#""",
    """.#..#
.....
.....
.#..#
.....""",
    """.....
.....
.##..
.##..
.....""",
    """#.###
.##.#
##.##
.#.#.
.##.#""",
]

TWO_SQUARE_MAPS = [
    """#..#
.##.
.##.
#..#""",
    """#...#
.....
..#.#
.....
#.#.#""",
    """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""",
    """.##..
.##.#
.....
#.##.
..##.""",
]

FIVE_SQUARE_MAP = """#.#.#
.....
#.#.#
.....
#.#.#"""

THIRTY_SQUARE_MAP = """#####
#####
#####
#####
#####"""

PART2_ONE_SQUARE_MAPS = [
    """#...#
.....
.....
.....
#...#""",
    """.#...
....#
.....
#....
...#.""",
    """..#..
.....
#...#
.....
..#..""",
    """....#..
.......
#......
.......
......#
.......
..#....""",
]

PART2_SIX_SQUARE_MAPS = [
    """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""",
    """..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""",
]

PART2_FIVE_SQUARE_MAP = """#.###
.##.#
##.##
.#.#.
.##.#"""

PART2_ONE_NINETY_SIX_SQUARE_MAP = """#######
#######
#######
#######
#######
#######
#######"""


def parse_map(map_data: str) -> list[list[str]]:
    return [list(line) for line in map_data.splitlines()]


class TestPart1:
    """Tests for part1 function."""

    @pytest.mark.parametrize("map_data", ONE_SQUARE_MAPS)
    def test_one_square(self, map_data):
        """Each of these small maps contains one square."""
        assert part1(parse_map(map_data)) == 1

    @pytest.mark.parametrize("map_data", TWO_SQUARE_MAPS)
    def test_two_squares(self, map_data):
        """These maps each contain two squares."""
        assert part1(parse_map(map_data)) == 2

    def test_five_squares(self):
        """This map contains 5 squares (four small and one large)."""
        assert part1(parse_map(FIVE_SQUARE_MAP)) == 5

    def test_thirty_squares(self):
        """This map contains 30 squares."""
        assert part1(parse_map(THIRTY_SQUARE_MAP)) == 30


class TestPart2:
    """Tests for part2 function (squares at any rotation)."""

    @pytest.mark.parametrize("map_data", PART2_ONE_SQUARE_MAPS)
    def test_one_square(self, map_data):
        """These maps each contain one square."""
        assert part2(parse_map(map_data)) == 1

    @pytest.mark.parametrize("map_data", PART2_SIX_SQUARE_MAPS)
    def test_six_squares(self, map_data):
        """These maps each contain 6 squares."""
        assert part2(parse_map(map_data)) == 6

    def test_five_squares(self):
        """This map contains 5 squares."""
        assert part2(parse_map(PART2_FIVE_SQUARE_MAP)) == 5

    def test_one_ninety_six_squares(self):
        """This map contains 196 squares."""
        assert part2(parse_map(PART2_ONE_NINETY_SIX_SQUARE_MAP)) == 196
