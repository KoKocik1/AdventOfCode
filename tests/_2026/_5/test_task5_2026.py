"""Tests for _2026/_5/main.py functions."""

from _2026._5.main import normalise, part1, part2


EXAMPLE_INPUT = "9 *9 /2 1->9 oct bksp"


def parse_example(data: str = EXAMPLE_INPUT):
    return normalise(data.split())


class TestPart1:
    """Tests for part1 function."""

    def test_example_sum(self):
        """Sum of distinct numbers reachable in at most 3 presses is 4268."""
        assert part1(parse_example()) == 4268


class TestPart2:
    """Tests for part2 function (any presses, max 4 digits)."""

    def test_example_sum(self):
        """Sum of distinct numbers reachable with any presses is 35332647."""
        assert part2(parse_example()) == 35332647
