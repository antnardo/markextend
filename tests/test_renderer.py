import sys

import pytest

from corpus import TEXTS
from markextend import Renderer, from_root


def test_no_text_gives_nothing(plain):
    assert plain.render(None) == plain.render("") == plain.render_inline(None) == ""


def test_a_line_has_no_paragraph_around_it(plain):
    assert plain.render_inline("**a** [b]{.red}") == '<strong>a</strong> <span class="mx-rouge">b</span>'


def test_without_math_a_dollar_is_a_dollar():
    assert Renderer(math=False).render("$5 and $6") == "<p>$5 and $6</p>\n"


@pytest.mark.parametrize(("on", "expected"), [(True, "©…"), (False, "(c)...")])
def test_typographer(on, expected):
    assert Renderer(typographer=on).render_inline("(c)...") == expected


def test_link_corrects_what_the_writer_typed_and_not_what_a_tag_gives():
    renderer = Renderer(link=from_root, link_class="file")
    html = renderer.render("[a](docs/1) [[pj:b]]", tags={"pj": {"b": "f/b"}})
    assert html == '<p><a href="/docs/1">a</a> <a href="f/b" class="file">b</a></p>\n'


def test_the_rules_of_the_site_see_the_links_of_the_tags(plain):
    seen = []

    def rule(state):
        seen.extend(c.attrs["href"] for t in state.tokens for c in t.children or () if c.type == "link_open")

    plain.render("[a](/a) [[pj:b]]", tags={"pj": {"b": "/b"}}, rules=[rule])
    assert seen == ["/a", "/b"]


def test_a_text_leaves_nothing_to_the_next(plain):
    plain.render("[r]: /x\n\n[[pj:a]] ![i](i)", images={"i": "/i"}, tags={"pj": {"a": "/a"}})
    assert plain.render("[r] [[pj:a]] ![i](i)") == "<p>[r] [[pj:a]] <em>i</em></p>\n"


class TestHighlight:
    def test_a_known_language_is_coloured_with_classes(self):
        html = Renderer(highlight=True).render("```python\ndef f(): pass\n```")
        assert html.startswith('<pre class="code"><code><span class="k">def</span>')
        assert "style=" not in html

    @pytest.mark.parametrize("language", ["", "klingon"])
    def test_an_unknown_one_stays_text(self, language):
        assert "a &lt; b\n</code></pre>" in Renderer(highlight=True).render(f"```{language}\na < b\n```")

    def test_without_pygments_the_error_says_what_to_install(self, monkeypatch):
        monkeypatch.setitem(sys.modules, "pygments", None)
        with pytest.raises(ImportError, match=r"markextend\[code\]"):
            Renderer(highlight=True)


class TestCutTexts:
    """A preview renders a text at every keystroke, so cut anywhere."""

    def test_a_quotation_that_ends_on_a_table_and_an_empty_line(self, plain):
        text = "> | a |\n> |---|\n>"
        assert plain.render(text) == plain.render(text + "\n")
        assert "<table>" in plain.render(text)

    @pytest.mark.parametrize("before", ["", "> ", ">", "- ", "> > ", "> - "])
    def test_no_cut_raises(self, plain, before):
        for text in [*TEXTS.values(), "| a |\n|---|\n", "- a\n  | b |\n  |---|\n  "]:
            quoted = "\n".join(before + line for line in text.split("\n"))
            for end in range(len(quoted) + 1):
                plain.render(quoted[:end])
                plain.render_inline(quoted[:end])

    def test_a_code_block_left_open_gains_no_line(self, plain):
        assert plain.render("```\nx") == "<pre><code>x</code></pre>\n"
