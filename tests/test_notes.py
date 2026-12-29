"""Footnotes: their numbers, their links, and what they leave alone."""

import re
from time import perf_counter

import pytest

from corpus import HOSTILE, TEXTS
from markextend import Renderer, Theme


@pytest.fixture(scope="module")
def noted():
    return Renderer(notes=True)


def numbers(html):
    """The numbers of the calls of the text, in order."""
    return re.findall(r">\[(\d+)\]</a></sup>", html.split("<section")[0])


def notes(html):
    """The words of each note, without its links back."""
    items = re.findall(r'<li id="[\w-]+">\n(.*?)</li>\n(?=<li id|</ol>\n</section>)', html, re.DOTALL)
    return [re.sub(r' <a [^>]*class="mx-retour".*?</a>|</?p>|\n', "", item) for item in items]


def dead_links(html):
    idents = re.findall(r' id="([^"]+)"', html)
    assert len(idents) == len(set(idents))
    return [target for target in re.findall(r'href="#([^"]+)"', html) if target not in idents]


def test_a_note_and_its_call_lead_to_each_other(noted):
    assert noted.render("A fact[^1].\n\n[^1]: The *source*.", notes_prefix="p12", language="en") == (
        '<p>A fact<sup class="mx-appel" id="p12-appel-1">'
        '<a href="#p12-note-1" role="doc-noteref" aria-label="Note 1">[1]</a></sup>.</p>\n'
        '<section class="mx-notes" role="doc-endnotes" aria-label="Notes">\n<hr />\n<ol>\n'
        '<li id="p12-note-1">\n<p>The <em>source</em>. <a href="#p12-appel-1" class="mx-retour"'
        ' role="doc-backlink" aria-label="Back to the text, note 1">\u21a9\ufe0e</a></p>\n</li>\n'
        "</ol>\n</section>\n"
    )


class TestNumbers:
    def test_they_follow_the_calls_not_the_definitions(self, noted):
        html = noted.render("a[^x] b[^y] c[^x]\n\n[^y]: Y\n[^x]: X")
        assert numbers(html) == ["1", "2", "1"] and notes(html) == ["X", "Y"]

    def test_a_note_called_twice_has_two_links_back(self, noted):
        html = noted.render("a[^1] b[^1]\n\n[^1]: n")
        assert html.count('class="mx-retour"') == 2 and "note 1, appel 2" in html
        assert dead_links(html) == []

    def test_a_note_that_only_a_note_calls_comes_after(self, noted):
        html = noted.render("a[^1] b[^2]\n\n[^1]: one[^3]\n[^2]: two\n[^3]: three[^1]")
        assert [note[:3] for note in notes(html)] == ["one", "two", "thr"]
        assert dead_links(html) == []


class TestWhatDoesNotPair:
    def test_a_call_without_a_note_stays_as_typed(self, noted):
        html = noted.render("a[^1] b[^none]\n\n[^1]: n")
        assert "b[^none]" in html and numbers(html) == ["1"]

    def test_a_note_never_called_does_not_show(self, noted):
        assert noted.render("a\n\n[^1]: never, see [^2]\n[^2]: nor this") == "<p>a</p>\n"

    def test_the_first_of_two_notes_of_a_name_counts(self, noted):
        assert notes(noted.render("a[^1]\n\n[^1]: one\n[^1]: other")) == ["one"]

    def test_a_call_in_code_or_after_a_backslash_is_text(self, noted):
        html = noted.render("`[^1]` \\[^1]\n\n[^1]: n")
        assert html == "<p><code>[^1]</code> [^1]</p>\n"

    def test_a_line_keeps_the_call_as_typed(self, noted):
        assert noted.render_inline("a[^1]") == "a[^1]"


class TestInsideANote:
    def test_it_is_read_and_resolved_as_the_text_is(self):
        def shout(state):
            for token in state.tokens:
                for child in token.children or ():
                    child.content = child.content.upper()

        html = Renderer(notes=True, link=lambda address: f"/seen{address}").render(
            "a[^1]\n\n[^1]: [t](/x) [[pj:a.zip|z]] $x$ [w]{.red}",
            tags={"pj": {"a.zip": "/m/3"}},
            rules=[shout],
        )
        (note,) = notes(html)
        assert '<a href="/seen/x">T</a>' in note and '<a href="/m/3" class="piece-jointe">Z</a>' in note
        assert '<span class="math">X</span>' in note and '<span class="mx-rouge">W</span>' in note
        assert dead_links(html) == []  # the rule of the site saw the note, not the links back

    @pytest.mark.parametrize(
        "body",
        ["one\n\n    two", "one\n\n    - item", "", "\n    ::: box\n    x\n    :::", "[[pdf:c.pdf]]"],
        ids=["paragraphs", "list", "empty", "block", "pdf"],
    )
    def test_whatever_it_ends_on_it_links_back_once(self, noted, body):
        html = noted.render(
            f"a[^1]\n\n[^1]: {body}",
            tags={"pdf": {"c.pdf": "/c"}},
            pdf_viewer=lambda pdf: "<object></object>\n",
        )
        assert html.count('class="mx-retour"') == 1 and dead_links(html) == []
        assert html.count("<p>") == html.count("</p>") and html.endswith("</p>\n</li>\n</ol>\n</section>\n")


class TestIdentifiers:
    def test_two_texts_of_a_page_share_none(self, noted):
        text = "a[^1] b[^1]\n\n[^1]: n"
        assert dead_links("".join(noted.render(text, notes_prefix=given) for given in ("t1", "t2"))) == []

    def test_unlike_prefixes_stay_unlike_once_made_safe(self, noted):
        given = ["a1", "a/1", "a 1", "a_1", "a-1", "é", "è", "a_2f_1"]
        html = "".join(noted.render("a[^1]\n\n[^1]: n", notes_prefix=each) for each in given)
        assert dead_links(html) == [] and re.findall(r'id="[^"]*[^\w"-]', html) == []

    def test_without_a_prefix_the_theme_gives_it(self):
        html = Renderer(Theme("doc-", bootstrap=True), notes=True).render("a[^1]\n\n[^1]: n")
        assert 'id="doc-note-1"' in html and 'class="doc-appel"' in html


@pytest.mark.parametrize(
    "text", ["[^" * 20_000, "[^" * 20_000 + "]", "a[^1] " * 5_000], ids=["open", "one_end", "called"]
)
def test_a_text_full_of_calls_does_not_hold_the_server(noted, text):
    start = perf_counter()
    noted.render(f"[^1]: n\n\n{text}")
    assert perf_counter() - start < 5  # it took 30 seconds


def test_the_labels_are_in_the_language_asked(noted):
    text = "a[^1]\n\n[^1]: n"
    assert "Retour au texte, note 1" in noted.render(text)
    assert "Back to the text, note 1" in noted.render(text, language="en")
    with pytest.raises(ValueError, match="'fr' or 'en'"):
        noted.render(text, language="de")


@pytest.mark.parametrize("text", [*TEXTS.values(), *HOSTILE, "a[^1] [^x]: b", "[^1]"])
def test_a_text_without_a_note_is_the_same(noted, plain, text):
    assert noted.render(text) == plain.render(text)


def test_a_renderer_reads_no_note_unless_asked(plain):
    assert plain.render("A long[^1]\n\n[^1]: note here") == "<p>A long[^1]</p>\n<p>[^1]: note here</p>\n"
