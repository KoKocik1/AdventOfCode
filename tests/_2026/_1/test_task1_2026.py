"""Tests for _2026/_1/part1.py functions."""

from _2026._1.part1 import part1, part2


EXAMPLE_IDS = [
    "57",
    "57",
    "55",
    "57",
    "76",
    "78",
    "57",
    "45",
    "43",
    "78",
    "43",
    "76",
    "43",
    "78",
    "57",
    "45",
    "57",
    "76",
    "43",
    "43",
    "76",
]


class TestPart1:
    """Tests for part1 function."""

    def test_given_data(self):
        """Test with the provided test data."""
        result = part1(EXAMPLE_IDS)

        assert result == 186276


class TestPart2:
    """Tests for part2 function."""

    def test_given_data(self):
        """Test with the provided test data."""
        result = part2(EXAMPLE_IDS)

        assert result == 193050
