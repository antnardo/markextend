import pytest

from markextend import Theme, guide_source, script, stylesheet
from markextend.cli import main


def test_css_writes_the_sheet(capsys):
    assert main(["css", "--prefix", "doc-", "--scope", ".article"]) == 0
    assert capsys.readouterr().out == stylesheet(Theme("doc-"), scope=".article")


def test_js_writes_the_script(capsys):
    assert main(["js"]) == 0
    assert capsys.readouterr().out == script()


def test_guide_writes_the_markdown(capsys):
    assert main(["guide", "en"]) == 0
    assert capsys.readouterr().out == guide_source("en")


@pytest.mark.parametrize("length", ["short", "cheatsheet"])
def test_guide_writes_the_other_lengths(capsys, length):
    assert main(["guide", "en", f"--{length}"]) == 0
    assert capsys.readouterr().out == guide_source("en", **{length: True})


def test_a_wrong_prefix_is_an_error_of_usage(capsys):
    with pytest.raises(SystemExit):
        main(["css", "--prefix", "a b"])
    assert "prefix" in capsys.readouterr().err
