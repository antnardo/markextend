"""The pages of docs/ for writers, made by scripts/writing_pages.py from the long help."""

import importlib.util
import re
from pathlib import Path

import pytest

from markextend import guide_source

ROOT = Path(__file__).parent.parent
CODE = re.compile(r"^(`{3,})\w*\n.*?^\1$|(`+)(?!`).+?(?<!`)\2(?!`)", re.M | re.S)


@pytest.fixture(scope="module")
def script():
    spec = importlib.util.spec_from_file_location("writing_pages", ROOT / "scripts" / "writing_pages.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize("language", ["fr", "en"])
class TestPages:
    def test_the_page_is_up_to_date(self, script, language):
        page = (ROOT / "docs" / f"WRITING_{language.upper()}.md").read_text(encoding="utf-8")
        assert page == script.writing_page(language), "run: uv run python scripts/writing_pages.py"

    def test_it_keeps_every_example(self, script, language):
        examples = [found[0] for found in CODE.finditer(guide_source(language))]
        page = [found[0] for found in CODE.finditer(script.writing_page(language))]
        assert examples == page and len(page) > 60

    def test_outside_the_examples_nothing_is_left_that_github_cannot_read(self, script, language):
        prose = CODE.sub("", script.writing_page(language))
        assert not re.search(r":::|\{\.|\[\[|\0|\$\$ \(|\\tag", prose)
