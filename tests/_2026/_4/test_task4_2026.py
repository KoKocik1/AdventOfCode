"""Tests for _2026/_4/main.py functions."""

import pytest
from _2026._4.main import part1


def parse_barcodes(data: str) -> list[list[str]]:
    return [list(line) for line in data.splitlines()]


SINGLE_BARCODES = [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
]

EXAMPLE = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???"""


class TestPart1:
    """Tests for part1 function."""

    @pytest.mark.parametrize("barcode,expected", SINGLE_BARCODES)
    def test_single_barcode(self, barcode, expected):
        """Fewest instructions for a single damaged barcode."""
        assert part1([list(barcode)]) == expected

    def test_example_total(self):
        """Example list totals 16 instructions."""
        assert part1(parse_barcodes(EXAMPLE)) == 16
