import pytest

FILES = {"a.zip": "/f/a.zip", "c.pdf": "/f/c.pdf"}
TAGS = {"pj": FILES, "pdf": FILES}


def viewer(request):
    return f"<{request.address}|{request.name}|{request.title}|{request.page}>\n"


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("see [[pj:a.zip]].", 'see <a href="/f/a.zip" class="piece-jointe">a.zip</a>.'),
        ("[[pj: a.zip | the <b> ]]", '<a href="/f/a.zip" class="piece-jointe">the &lt;b&gt;</a>'),
        ("[[pj:a.zip]][[pj:none]]", '<a href="/f/a.zip" class="piece-jointe">a.zip</a><em>none</em>'),
        ("[[pj:none|words]]", "<em>words</em>"),
        ("`[[pj:a.zip]]`", "<code>[[pj:a.zip]]</code>"),
        ("[[other:a.zip]] [[pj:]]", "[[other:a.zip]] [[pj:]]"),
        ("[[pdf:c.pdf#page=3|p. 3]]", '<a href="/f/c.pdf#page=3" class="piece-jointe">p. 3</a>'),
        ("[[pj:c.pdf#page=03]]", '<a href="/f/c.pdf#page=3" class="piece-jointe">c.pdf</a>'),
        ("[[pj:none#page=3]]", "<em>none</em>"),
        ('[[pj:c.pdf#page=3"x]]', "<em>c.pdf#page=3&quot;x</em>"),
    ],
)
def test_a_tag_in_a_line(plain, text, expected):
    assert plain.render(text, tags=TAGS) == f"<p>{expected}</p>\n"


def test_without_tags_the_text_stays_as_typed(plain):
    assert plain.render("[[pj:a.zip]]") == "<p>[[pj:a.zip]]</p>\n"


def test_a_function_can_resolve_the_names(plain):
    html = plain.render(
        "[[doc:7]] [[doc:x]]", tags={"doc": lambda name: f"/d/{name}" if name.isdigit() else None}
    )
    assert html == '<p><a href="/d/7" class="piece-jointe">7</a> <em>x</em></p>\n'


def test_an_address_keeps_its_own_anchor(plain):
    html = plain.render("[[doc:7#page=3]]", tags={"doc": {"7": "/d/7#part"}})
    assert 'href="/d/7#part"' in html


class TestViewer:
    def test_alone_in_its_paragraph_a_pdf_is_shown(self, plain):
        html = plain.render(
            "before\n\n[[pdf:c.pdf#page=3|The lecture]]\n\nafter", tags=TAGS, pdf_viewer=viewer
        )
        assert html == "<p>before</p>\n</f/c.pdf|c.pdf|The lecture|3>\n<p>after</p>\n"

    def test_two_in_a_row(self, plain):
        html = plain.render("[[pdf:c.pdf]]\n\n[[pdf:c.pdf]]", tags=TAGS, pdf_viewer=viewer)
        assert html == "</f/c.pdf|c.pdf||1>\n" * 2

    @pytest.mark.parametrize("text", ["see [[pdf:c.pdf]]", "# [[pdf:c.pdf]]", "[[pj:c.pdf]]", "[[pdf:none]]"])
    def test_elsewhere_it_stays_a_tag(self, plain, text):
        assert "|" not in plain.render(text, tags=TAGS, pdf_viewer=viewer)

    def test_without_a_viewer_it_is_a_link(self, plain):
        assert plain.render("[[pdf:c.pdf]]", tags=TAGS).startswith('<p><a href="/f/c.pdf"')
