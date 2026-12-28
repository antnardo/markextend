import pytest

from markextend import NAMES, Theme


def test_the_prefix_goes_on_every_word():
    assert Theme("doc-").text(["info", "gray"]) == "doc-encadre doc-info doc-gris"


def test_bootstrap_keeps_the_prefix_for_what_it_lacks():
    theme = Theme("doc-", bootstrap=True)
    assert theme.text(["info", "center", "box"]) == "alert alert-info text-center doc-cadre"


def test_a_class_is_written_once():
    assert Theme("doc-").text(["info", "tip", "info"]) == "doc-encadre doc-info doc-astuce"


@pytest.mark.parametrize("bootstrap", [False, True])
def test_every_name_has_a_class(bootstrap):
    assert all(Theme(bootstrap=bootstrap).text([name]) for name in NAMES.values())


@pytest.mark.parametrize("prefix", ["", '"', "a b", "é-", "1-", "a.b"])
def test_a_prefix_that_is_not_a_class_is_refused(prefix):
    with pytest.raises(ValueError, match="prefix"):
        Theme(prefix)
