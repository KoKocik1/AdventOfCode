"""Tests for _2026/_5/main.py functions."""

import pytest
from _2026._5.main import part1


EXAMPLE_BUTTONS = ["[9]", "[*9]", "[/2]", "[1->9]", "[oct]", "[bksp]"]

EXAMPLE_REACHABLE = {
    0,
    1,
    2,
    4,
    5,
    8,
    9,
    11,
    13,
    36,
    40,
    49,
    81,
    89,
    99,
    119,
    121,
    143,
    729,
    819,
    891,
    999,
}

# Example sequences from the puzzle statement (one way to reach each number).
EXAMPLE_SEQUENCES = [
    (0, []),
    (1, ["[9]", "[oct]", "[bksp]"]),
    (2, ["[9]", "[/2]", "[/2]"]),
    (4, ["[9]", "[/2]"]),
    (5, ["[9]", "[oct]", "[/2]"]),
    (8, ["[9]", "[*9]", "[bksp]"]),
    (9, ["[9]"]),
    (11, ["[9]", "[oct]"]),
    (13, ["[9]", "[oct]", "[oct]"]),
    (36, ["[9]", "[/2]", "[*9]"]),
    (40, ["[9]", "[*9]", "[/2]"]),
    (49, ["[9]", "[9]", "[/2]"]),
    (81, ["[9]", "[*9]"]),
    (89, ["[9]", "[*9]", "[1->9]"]),
    (99, ["[9]", "[9]"]),
    (119, ["[9]", "[oct]", "[9]"]),
    (121, ["[9]", "[*9]", "[oct]"]),
    (143, ["[9]", "[9]", "[oct]"]),
    (729, ["[9]", "[*9]", "[*9]"]),
    (819, ["[9]", "[*9]", "[9]"]),
    (891, ["[9]", "[9]", "[*9]"]),
    (999, ["[9]", "[9]", "[9]"]),
]


def parse_buttons(data: str) -> list[str]:
    return data.split()


class TestPart1:
    """Tests for part1 function."""

    def test_example_sum(self):
        """Sum of distinct numbers reachable in at most 3 presses is 4268."""
        assert part1(EXAMPLE_BUTTONS) == 4268

    def test_example_from_string(self):
        """Same example parsed from a single input line."""
        assert part1(parse_buttons("[9] [*9] [/2] [1->9] [oct] [bksp]")) == 4268

    def test_example_reachable_count(self):
        """Example has 22 distinct reachable numbers."""
        assert len(EXAMPLE_REACHABLE) == 22
        assert sum(EXAMPLE_REACHABLE) == 4268

    @pytest.mark.parametrize("value,sequence", EXAMPLE_SEQUENCES)
    def test_example_sequence_length(self, value, sequence):
        """Each documented example uses at most three button presses."""
        assert len(sequence) <= 3
        assert value in EXAMPLE_REACHABLE
