import time

import pytest

from markextend import Theme
from markextend.attributes import block_attributes, span_attributes

THEME = Theme()


@pytest.mark.parametrize(
    "info", ["center gray", "{.center .gray}", "{.Centre .GRIS #x width=3}", "{.a center .gray}"]
)
def test_a_block_reads_bare_and_dotted_names(info):
    assert block_attributes(info, THEME) == {"class": "mx-centre mx-gris"}


@pytest.mark.parametrize("info", ["", "unknown", "{.unknown}", "#center", '{class="center"}'])
def test_what_is_unknown_leaves_nothing(info):
    assert block_attributes(info, THEME) == {}


@pytest.mark.parametrize("colour", ["#abc", "#C62828", "red"])
def test_a_colour_goes_in_a_data_attribute(colour):
    assert block_attributes(f"{{color={colour}}}", THEME) == {"data-couleur": colour}


@pytest.mark.parametrize("colour", ["#12345", "expression(1)", "red;x", "re", ""])
def test_what_is_not_a_colour_is_ignored(colour):
    assert span_attributes({"color": colour}, THEME) == {}


def test_a_span_ignores_the_names_of_blocks():
    assert span_attributes({"class": "center box red", "onclick": "x"}, THEME) == {"class": "mx-rouge"}


def test_a_long_word_is_read_in_proportion_to_its_length():
    start = time.perf_counter()
    block_attributes("a" * 200_000, THEME)
    assert time.perf_counter() - start < 1
