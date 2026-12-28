import pytest

IMAGES = {"a.png": "/i/a.png", "s.svg": "/i/s.svg", "été 1.png": "/i/2"}


class TestFormulas:
    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("$a < b$", '<p><span class="math inline"><span class="math">a &lt; b</span></span></p>\n'),
            ("so $$x$$ then", '<p>so <span class="math affichee">x</span> then</p>\n'),
            ("so\n$$x$$", '<p>so\n<span class="math affichee">x</span></p>\n'),
            ("$$\nx\n$$", '<div class="math block">\n<span class="math affichee">x</span>\n</div>\n'),
            (
                "$$x$$ (<1>)",
                '<div class="mx-equation"><span class="math affichee">x</span>'
                '<span class="mx-etiquette">(&lt;1&gt;)</span></div>\n',
            ),
            ("\\$5 and \\$6", "<p>$5 and $6</p>\n"),
        ],
    )
    def test_a_formula_is_escaped_in_its_span(self, plain, text, expected):
        assert plain.render(text) == expected


class TestBlocks:
    def test_a_block_of_classes(self, plain, bootstrap):
        text = "::: {.centre .petit}\nText.\n:::"
        assert plain.render(text) == '<div class="mx-centre mx-petit">\n<p>Text.</p>\n</div>\n'
        assert bootstrap.render(text) == '<div class="text-center small">\n<p>Text.</p>\n</div>\n'

    @pytest.mark.parametrize(
        ("name", "css", "with_bootstrap"),
        [
            ("info", "mx-encadre mx-info", "alert alert-info"),
            ("astuce", "mx-encadre mx-astuce", "alert alert-success"),
            ("warning", "mx-encadre mx-attention", "alert alert-warning"),
            ("danger", "mx-encadre mx-danger", "alert alert-danger"),
        ],
    )
    def test_the_boxes(self, plain, bootstrap, name, css, with_bootstrap):
        assert plain.render(f"::: {name}\nT\n:::").startswith(f'<div class="{css}">')
        assert bootstrap.render(f"::: {name}\nT\n:::").startswith(f'<div class="{with_bootstrap}">')

    @pytest.mark.parametrize("opening", [":::", "::: unknown"])
    def test_a_block_without_a_known_class_is_bare(self, plain, opening):
        assert plain.render(f"{opening}\nText.\n:::") == "<div>\n<p>Text.</p>\n</div>\n"

    def test_words_in_a_line(self, plain):
        assert (
            plain.render('[a]{.rouge} [b]{.center} [c]{color="#c62828"}')
            == '<p><span class="mx-rouge">a</span> <span>b</span> <span data-couleur="#c62828">c</span></p>\n'
        )


class TestImages:
    @pytest.mark.parametrize(
        ("source", "css", "with_bootstrap"),
        [
            ("a.png", "mx-img", "img-fluid"),
            ("a.png#50,centre", "mx-img mx-img-50 mx-img-centre", "img-fluid w-50 d-block mx-auto"),
            ("a.png#Pleine,nope", "mx-img mx-img-100", "img-fluid w-100"),
            ("a.png#25,left", "mx-img mx-img-25 mx-img-gauche", "img-fluid w-25 float-start me-3 mb-2"),
            ("s.svg", "mx-img schema", "img-fluid schema"),
        ],
    )
    def test_the_settings_are_classes(self, plain, bootstrap, source, css, with_bootstrap):
        assert f'<img class="{css}" src="/i/' in plain.render(f"![x]({source})", images=IMAGES)
        assert f'<img class="{with_bootstrap}" src="/i/' in bootstrap.render(f"![x]({source})", images=IMAGES)

    def test_a_name_with_accents_and_spaces_is_found(self, plain):
        assert 'src="/i/2"' in plain.render("![x](<été 1.png>)", images=IMAGES)

    @pytest.mark.parametrize(
        ("text", "expected"),
        [
            ("![a *b*](none.png)", "a b"),
            ("![](none.png#50)", "none.png"),
            ("![x](https://example.org/a.png)", "x"),
        ],
    )
    def test_an_unknown_image_gives_way_to_its_caption(self, plain, text, expected):
        assert plain.render(text, images=IMAGES) == f"<p><em>{expected}</em></p>\n"

    def test_a_title_shows_under_the_image(self, plain):
        assert plain.render('![x](a.png#50 "Figure <1>")', images=IMAGES) == (
            '<p><span class="mx-figure mx-img-50"><img class="mx-img" src="/i/a.png" alt="x" loading="lazy">'
            '<span class="mx-legende">Figure &lt;1&gt;</span></span></p>\n'
        )
