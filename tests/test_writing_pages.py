"""The pages of docs/ for writers, and the pictures that scripts/writing_images.py makes of their examples."""

import importlib.util
import json
import re
from pathlib import Path

import pytest

from markextend import IMAGE_NAMES, NAMES, Renderer

ROOT = Path(__file__).parent.parent
PAGES = ["WRITING_FR.md", "WRITING_EN.md"]


def _script():
    spec = importlib.util.spec_from_file_location("writing_images", ROOT / "scripts" / "writing_images.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


SCRIPT = _script()
EXAMPLES = [
    pytest.param(source, id=picture) for page in PAGES for picture, source in SCRIPT.examples(page).items()
]


def _anchor(heading):
    return re.sub(r"[^\w -]", "", heading.lower()).replace(" ", "-")


def test_the_pictures_are_up_to_date():
    pictured = json.loads((ROOT / "docs" / "images" / "examples.json").read_text(encoding="utf-8"))
    assert pictured == SCRIPT.digests(), "run scripts/writing_images.py, as its docstring says"
    assert {f"images/{file.name}" for file in (ROOT / "docs" / "images").glob("*.png")} == set(pictured)


def test_both_pages_have_the_same_parts():
    french, english = ((ROOT / "docs" / page).read_text(encoding="utf-8") for page in PAGES)
    shape = re.compile(r"^(?:#+(?= )|`{3,}\w*|\|(?= )|- (?=\S)|<img)", re.MULTILINE)
    assert shape.findall(french) == shape.findall(english)


@pytest.mark.parametrize("page", PAGES)
class TestPage:
    def test_every_example_has_its_picture(self, page):
        text = (ROOT / "docs" / page).read_text(encoding="utf-8")
        pictures = SCRIPT.examples(page)
        assert len(pictures) == len(re.findall(r"^`{3,}markdown$", text, re.MULTILINE)) > 20
        assert re.findall(r'<img src="([^"]+)"', text) == list(pictures)

    def test_every_name_is_there(self, page):
        text = (ROOT / "docs" / page).read_text(encoding="utf-8")
        assert [name for name in {*NAMES, *IMAGE_NAMES} if f"`{name}`" not in text] == []

    def test_the_links_inside_the_page_lead_somewhere(self, page):
        prose = re.sub(
            r"^(`{3,})\w*\n.*?^\1$", "", (ROOT / "docs" / page).read_text("utf-8"), flags=re.M | re.S
        )
        headings = {_anchor(heading) for heading in re.findall(r"^#+ (.+)$", prose, re.MULTILINE)}
        links = set(re.findall(r"\]\(#([^)]+)\)", prose))
        assert links <= headings and len(links) > 18


@pytest.mark.parametrize("source", EXAMPLES)
def test_an_example_leaves_no_syntax_behind(source):
    html = Renderer(notes=True, videos=True).render(source, images=str, tags={"pj": str, "pdf": str})
    words = re.sub(r"<(code|pre)\b.*?</\1>|<span class=\"math.*?</span>|<[^>]+>", "", html, flags=re.S)
    assert not re.search(r":::|\{\.|\]\(|\[\[|\*\*|~~|\[\^|<div>|<span>", words)
