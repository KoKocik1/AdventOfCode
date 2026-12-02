"""Tests for _2026/_2/main.py functions."""

from _2026._2.main import part1, part2


TEST_DATA_1 = list("obbvb")
TEST_DATA_2 = list("vrvbvg")

class TestPart1:
    """Tests for part1 function."""

    def test_given_data(self):
        """Test with the provided test data."""
        result = part1(TEST_DATA_1)

        assert result == 16


class TestPart2:
    """Tests for part2 function."""

    def test_given_data(self):
        """Test with the provided test data."""
        result = part2(TEST_DATA_2)

        assert result == 33
