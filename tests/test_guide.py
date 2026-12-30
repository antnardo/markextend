import re
from pathlib import Path

import pytest

from markextend import Renderer, __version__, guide_source
from markextend.guide import OPTIONAL
from markextend.names import IMAGE_NAMES, NAMES

ROOT = Path(__file__).parent.parent
LANGUAGES = pytest.mark.parametrize("language", ["fr", "en"])
LENGTHS = pytest.mark.parametrize(
    "length", [{}, {"short": True}, {"cheatsheet": True}], ids=["long", "short", "cheatsheet"]
)
#: What a guide mentions only where the site offers it.
SIGNS = {
    "math": "$$",
    "code": "```python",
    "images": "![",
    "pj": "[[pj:",
    "pdf": "[[pdf:",
    "notes": "[^1]",
    "videos": "[[video:",
}


def words_in_code(source):
    return set(re.findall(r"[a-zé]+", " ".join(re.findall(r"`[^`\n]+`", source))))


@LANGUAGES
@LENGTHS
class TestEveryLength:
    def test_every_class_it_names_exists(self, language, length):
        source = guide_source(language, **length)
        named = re.findall(r"(?:\{| )\.([a-zé]+)(?=[ }])", source)
        named += re.findall(r"^ *:::+ ([a-zé]+)|`::: ([a-zé]+)`", source, re.M)
        named = {word for found in named for word in ([found] if isinstance(found, str) else found) if word}
        assert named and named <= set(NAMES)

    def test_it_shows_every_class_and_every_setting_of_an_image(self, language, length):
        source = guide_source(language, **length)
        words = set(re.findall(r"[a-zé]+", source)) if "cheatsheet" in length else words_in_code(source)
        assert {NAMES[word] for word in words if word in NAMES} == set(NAMES.values())
        settings = {name for name in IMAGE_NAMES.values() if name.isalpha()}
        assert {IMAGE_NAMES[word] for word in words if word in IMAGE_NAMES} == settings

    @pytest.mark.parametrize("part", sorted(OPTIONAL))
    def test_a_part_shows_only_where_it_is_offered(self, language, length, part):
        assert SIGNS[part] in guide_source(language, {part}, **length)
        without = guide_source(language, OPTIONAL - {part}, **length)
        assert SIGNS[part] not in without
        assert all(SIGNS[other] in without for other in OPTIONAL - {part})

    def test_nothing_optional_leaves_no_trace(self, language, length):
        source = guide_source(language, (), **length, headings=False)
        assert not any(sign in source for sign in ("$", "[[", "![", "<!--", "`##", "\n\n\n"))

    def test_the_headings_can_be_left_out(self, language, length):
        assert "`## T" in guide_source(language, **length)
        assert "`## T" not in guide_source(language, **length, headings=False)

    def test_a_renderer_without_formulas_does_not_mention_them(self, language, length):
        assert "$" in Renderer().guide(language, **length)
        assert "$" not in Renderer(math=False).guide(language, **length)

    def test_a_renderer_mentions_footnotes_only_if_it_reads_them(self, language, length):
        assert "[^1]" not in Renderer().guide(language, **length)
        html = Renderer(notes=True).guide(language, **length)
        assert "[^1]" in html and "<section" not in html  # the help shows how, it has no note of its own

    def test_a_renderer_mentions_videos_only_if_it_reads_them(self, language, length):
        assert "[[video:" not in Renderer().guide(language, **length)
        html = Renderer(videos=True).guide(language, **length)
        assert "[[video:" in html and "<figure" not in html

    def test_the_lines_of_the_site_end_the_last_list(self, language, length):
        html = Renderer().guide(language, **length, extra=["**Own**: `one`", "two\nlines"], more=False)
        assert html.endswith("<li><strong>Own</strong>: <code>one</code></li>\n<li>two\nlines</li>\n</ul>\n")


def test_the_lines_of_the_site_speak_the_language_of_the_help():
    video = "[[video:https://youtu.be/abcdefghijk]]"
    assert "Play the video on YouTube" in Renderer(videos=True).guide("en", extra=[video])


@LENGTHS
def test_both_languages_have_the_same_parts(length):
    def outline(language):
        source = guide_source(language, **length)
        source = re.sub(r"^ *(`{3,}).*?^ *\1$", "CODE", source, flags=re.M | re.S)
        return re.findall(r"^(#+ |- \*\*|\| |CODE|:::+)", source, re.M)

    def conditions(language):
        return [part for part in sorted(OPTIONAL) if SIGNS[part] in guide_source(language, **length)]

    assert outline("fr") == outline("en") and len(outline("fr")) >= 5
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
class TestCheatsheet:
    OPTIONS = sorted({*OPTIONAL, "headings"})

    @pytest.mark.parametrize("chosen", range(2 ** len(OPTIONS)))
    def test_whatever_is_left_out_each_line_reads_well(self, language, chosen):
        offered = {name for bit, name in enumerate(self.OPTIONS) if chosen >> bit & 1}
        source = guide_source(language, offered, cheatsheet=True, headings="headings" in offered, more=False)
        assert {name for name in OPTIONAL if SIGNS[name] in source} == offered - {"headings"}
        lines = source.splitlines()
        assert len(lines) == 4 + sum(name in offered for name in ("images", "math", "notes", "videos"))
        for line in lines:
            assert line.startswith("- ")
            words = re.sub(r"(`+) ?.+? ?\1(?!`)", "X", line[2:])  # what is left is prose
            assert "`" not in words and "<!--" not in words and "  " not in words
            assert not re.search(r"^\W*[,;:]|[,;:]\s*$|[,;:]\s*[,;:]|\s,|\(\s*\)|XX", words.replace("**", ""))

    def test_it_is_a_tight_list_without_a_block_of_code(self, language):
        html = Renderer(highlight=True).guide(language, cheatsheet=True)
        assert html.count("<li>") == 7 and not re.search("<(p|pre|h[1-6])[ >]", html)
        source = guide_source(language, cheatsheet=True)
        assert len(source) < 0.6 * len(guide_source(language, short=True))

    def test_it_ends_on_the_page_of_its_version_and_language(self, language):
        html = Renderer().guide(language, cheatsheet=True, extra=["own"])
        last = html.split("<li>")[-1]
        page = f"docs/WRITING_{language.upper()}.md"
        assert f'href="https://github.com/antnardo/markextend/blob/v{__version__}/{page}"' in last
        assert 'target="_blank" rel="noopener"' in last  # a text is being written beside it
        assert (ROOT / page).exists() and re.search("partie|part", last)

    def test_a_site_gives_its_own_page_or_none(self, language):
        last = Renderer().guide(language, cheatsheet=True, more="/help/?a=1&b=(2)").split("<li>")[-1]
        assert 'href="/help/?a=1&amp;b=(2)"' in last and not re.search("partie|part", last)
        assert "<a " not in Renderer().guide(language, cheatsheet=True, more=False)

    def test_the_other_lengths_do_not_change(self, language):
        assert all("github.com" not in guide_source(language, short=short) for short in (False, True))

    def test_it_shows_the_same_number_of_examples_in_both_languages(self, language):
        examples = [guide_source(each, cheatsheet=True).count("`") for each in (language, "en")]
        assert examples[0] == examples[1]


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


def test_two_lengths_at_once_are_refused():
    with pytest.raises(ValueError, match="either short"):
        guide_source(short=True, cheatsheet=True)


@pytest.mark.parametrize("address", ["/a b", "/a>", "/a\nb"])
def test_an_address_that_would_break_the_link_is_refused(address):
    with pytest.raises(ValueError, match="address"):
        guide_source(cheatsheet=True, more=address)
