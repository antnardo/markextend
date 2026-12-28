import re

import pytest

from markextend import Renderer, guide_source
from markextend.guide import OPTIONAL
from markextend.names import IMAGE_NAMES, NAMES

LANGUAGES = pytest.mark.parametrize("language", ["fr", "en"])
LENGTHS = pytest.mark.parametrize("short", [False, True], ids=["long", "short"])
#: What a guide mentions only where the site offers it.
SIGNS = {"math": "$$", "code": "```python", "images": "![", "pj": "[[pj:", "pdf": "[[pdf:"}


def words_in_code(source):
    return set(re.findall(r"[a-zé]+", " ".join(re.findall(r"`[^`\n]+`", source))))


@LANGUAGES
@LENGTHS
class TestBothLengths:
    def test_every_class_it_names_exists(self, language, short):
        source = guide_source(language, short=short)
        named = re.findall(r"(?:\{| )\.([a-zé]+)(?=[ }])", source)
        named += re.findall(r"^ *:::+ ([a-zé]+)|`::: ([a-zé]+)`", source, re.M)
        named = {word for found in named for word in ([found] if isinstance(found, str) else found) if word}
        assert named and named <= set(NAMES)

    def test_it_shows_every_class_and_every_setting_of_an_image(self, language, short):
        words = words_in_code(guide_source(language, short=short))
        assert {NAMES[word] for word in words if word in NAMES} == set(NAMES.values())
        settings = {name for name in IMAGE_NAMES.values() if name.isalpha()}
        assert {IMAGE_NAMES[word] for word in words if word in IMAGE_NAMES} == settings

    @pytest.mark.parametrize("part", sorted(OPTIONAL))
    def test_a_part_shows_only_where_it_is_offered(self, language, short, part):
        assert SIGNS[part] in guide_source(language, {part}, short=short)
        without = guide_source(language, OPTIONAL - {part}, short=short)
        assert SIGNS[part] not in without
        assert all(SIGNS[other] in without for other in OPTIONAL - {part})

    def test_nothing_optional_leaves_no_trace(self, language, short):
        source = guide_source(language, (), short=short, headings=False)
        assert not any(sign in source for sign in ("$", "[[", "![", "<!--", "`##", "\n\n\n"))

    def test_the_headings_can_be_left_out(self, language, short):
        assert "`## T" in guide_source(language, short=short)
        assert "`## T" not in guide_source(language, short=short, headings=False)

    def test_a_renderer_without_formulas_does_not_mention_them(self, language, short):
        assert "$" in Renderer().guide(language, short=short)
        assert "$" not in Renderer(math=False).guide(language, short=short)

    def test_the_lines_of_the_site_end_the_last_list(self, language, short):
        html = Renderer().guide(language, short=short, extra=["**Own**: `one`", "two\nlines"])
        assert html.endswith("<li><strong>Own</strong>: <code>one</code></li>\n<li>two\nlines</li>\n</ul>\n")


@LENGTHS
def test_both_languages_have_the_same_parts(short):
    def outline(language):
        source = guide_source(language, short=short)
        source = re.sub(r"^ *(`{3,}).*?^ *\1$", "CODE", source, flags=re.M | re.S)
        return re.findall(r"^(#+ |- \*\*|\| |CODE|:::+)", source, re.M)

    def conditions(language):
        return [part for part in sorted(OPTIONAL) if SIGNS[part] in guide_source(language, short=short)]

    assert outline("fr") == outline("en") and len(outline("fr")) > 10
    assert conditions("fr") == conditions("en")


@LANGUAGES
class TestShort:
    def test_it_is_one_tight_list_much_shorter_than_the_page(self, language):
        html = Renderer(highlight=True).guide(language, short=True)
        assert (
            html.startswith("<ul>\n<li>")
            and html.endswith("</ul>\n")
            and "<h" not in html
            and "<p>" not in html
        )
        assert len(re.findall(r"^<ul>", html, re.M)) == 1
        assert len(guide_source(language, short=True).split()) < 0.6 * len(guide_source(language).split())


@LANGUAGES
class TestLong:
    def test_it_is_the_default(self, language):
        assert guide_source(language) == guide_source(language, short=False)
        assert guide_source(language).startswith("# ")

    def test_a_renderer_offers_what_it_does(self, language):
        html = Renderer(highlight=True).guide(language, images=False, tags=["pj"])
        assert 'class="mx-equation"' in html and "[[pj:" in html and '<span class="nb">print</span>' in html
        assert "[[pdf:" not in html and "![" not in html and "&lt;!--" not in html

    def test_its_title_takes_the_level_of_the_page(self, language):
        first, third = (Renderer().guide(language, level=level, extra=["own"]) for level in (1, 3))
        assert third == re.sub(r"(</?h)([12])>", lambda heading: f"{heading[1]}{int(heading[2]) + 2}>", first)
        assert first.count("<h1>") == 1 and first.count("<h2>") > 8


def test_another_language_is_refused():
    with pytest.raises(ValueError, match="'fr' or 'en'"):
        guide_source("de")


@pytest.mark.parametrize("level", [0, 6])
def test_a_level_without_room_for_the_sections_is_refused(level):
    with pytest.raises(ValueError, match="from 1 to 5"):
        guide_source(level=level)


def test_a_string_is_not_a_list_of_lines():
    with pytest.raises(TypeError, match="list of lines"):
        guide_source(extra="one line")
