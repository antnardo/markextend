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
    classes += theme.own(
        "tableau colonne-courte equation etiquette figure legende video video-cadre video-bouton"
    ).split()
    # these two only say what the block is; what is in it is styled
    assert [c for c in classes if not re.search(rf"\.{c}(?![\w-])", css)] == []


@pytest.mark.parametrize("theme", [Theme(), Theme(bootstrap=True)], ids=["own", "bootstrap"])
def test_a_box_stands_beside_a_floating_image(theme):
    rule = re.search(r"^(.*)\{ display: flow-root; \}$", stylesheet(theme), re.M)
    boxes = [theme.text([name]).split()[0] for name in ("box", "info", "tip", "warning", "danger")]
    assert rule and all(re.search(rf"\.{css}(?![\w-])", rule[1]) for css in boxes)


@pytest.mark.parametrize("theme", [Theme(), Theme(bootstrap=True)], ids=["own", "bootstrap"])
def test_on_a_phone_small_and_floating_images_take_the_width(theme):
    phone = stylesheet(theme).split("@media (max-width: 700px)")[1].split("\n}")[0]
    for setting in ("25", "50", "left", "right"):
        assert re.search(rf"\.{theme.image([setting]).split()[0]}(?![\w-])", phone)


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


def test_a_numbered_formula_keeps_its_number_on_its_side_of_an_image():
    """Its number is placed at the right edge of a box that a floating image must narrow."""
    rule = re.search(r"\.mx-equation \{([^}]*)\}", stylesheet())
    assert "display: flow-root" in rule[1]
