import re

import pytest

from markextend import NAMES, Theme, stylesheet
from markextend.names import IMAGE_NAMES


def test_every_class_of_the_package_is_styled():
    theme = Theme("doc-")
    css = stylesheet(theme)
    classes = " ".join(
        [*(theme.text([n]) for n in NAMES.values()), theme.image(IMAGE_NAMES.values())]
    ).split()
    classes += theme.own("tableau colonne-courte equation etiquette figure legende").split()
    # these two only say what the block is; what is in it is styled
    assert [c for c in classes if not re.search(rf"\.{c}(?![\w-])", css)] == []


def test_the_prefix_and_the_scope_replace_the_default_ones():
    css = stylesheet(Theme("doc-"), scope=".article")
    assert ".article .doc-cadre {" in css and "var(--doc-border)" in css
    assert not re.search(r"\bmx\b", css)


def test_the_scope_is_the_prefix_without_its_dash():
    assert ".doc .doc-cadre {" in stylesheet(Theme("doc-"))


def test_the_default_sheet_is_the_file_as_it_is():
    assert ".mx .mx-cadre {" in stylesheet()


@pytest.mark.parametrize("scope", ["a, b", "a {", "</style>"])
def test_a_scope_that_is_not_a_selector_is_refused(scope):
    with pytest.raises(ValueError, match="scope"):
        stylesheet(scope=scope)
