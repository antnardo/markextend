import pytest

TABLES = (
    "| Year | Document | Copy |\n| --- | --- | :-: |\n"
    "| 2026 | [A long enough document](https://example.org/a.pdf) | [copy](https://example.org/b/c.pdf) |\n\n"
    "| Year | Document |\n| --- | --- |\n| 2025 | Short |\n"
)
SHORT = "mx-colonne-courte"


def test_an_alignment_is_a_class(plain, bootstrap):
    text = "| a | b | c | d |\n|:--|:-:|--:|---|\n| 1 | 2 | 3 | 4 |"
    assert (
        '<tr>\n<td class="mx-gauche">1</td>\n<td class="mx-centre">2</td>\n'
        '<td class="mx-droite">3</td>\n<td>4</td>\n</tr>' in plain.render(text)
    )
    assert '<th class="text-start">a</th>\n<th class="text-center">b</th>' in bootstrap.render(text)


def test_a_table_scrolls_in_its_block(plain, bootstrap):
    text = "| a |\n|---|\n| 1 |"
    assert plain.render(text).startswith('<div class="table-scroll"><table>\n')
    assert bootstrap.render(text).startswith(
        '<div class="table-responsive"><table class="table table-sm table-bordered w-auto mx-tableau">\n'
    )
    assert plain.render(text).endswith("</table>\n</div>\n")


class TestSameWidth:
    @pytest.mark.parametrize("name", ["samewidth", "{.memelargeur}", "{.petit .mêmelargeur}"])
    def test_every_table_of_the_block(self, bootstrap, name):
        html = bootstrap.render(f"::: {name}\n{TABLES}:::")
        assert html.count('<table class="table table-sm table-bordered mx-tableau">') == 2

    def test_a_short_column_is_measured_on_the_words_read_not_on_its_links(self, plain):
        html = plain.render(f"::: samewidth\n{TABLES}:::")
        assert f'<td class="{SHORT}">2026</td>' in html
        assert f'<td class="mx-centre {SHORT}"><a href="https://example.org/b/c.pdf">copy</a></td>' in html

    def test_columns_of_a_same_heading_are_measured_together(self, plain):
        assert "<td>Short</td>" in plain.render(f"::: samewidth\n{TABLES}:::")

    def test_one_column_always_takes_what_is_left(self, plain):
        html = plain.render("::: samewidth\n| a | b |\n|---|---|\n| 1 | two |\n:::")
        assert f'<td class="{SHORT}">1</td>\n<td>two</td>' in html

    def test_an_image_is_never_short(self, plain):
        text = "::: samewidth\n| a | b |\n|---|---|\n| ![x](x.png) | a rather long cell |\n:::"
        assert SHORT not in plain.render(text, images={"x.png": "/x.png"})

    def test_a_tag_counts_for_its_words(self, plain):
        text = (
            "::: samewidth\n| a | b |\n|---|---|\n| [[pj:a-long-name.pdf\\|copy]] | a rather long cell |\n:::"
        )
        assert f'<td class="{SHORT}"><a' in plain.render(text, tags={"pj": {"a-long-name.pdf": "/1"}})

    def test_inside_an_inner_block_and_not_after(self, bootstrap):
        html = bootstrap.render(f":::: samewidth\n::: small\n{TABLES}:::\n::::\n\n{TABLES}")
        inside, after = html.split("</div>\n</div>\n</div>\n")
        assert "w-auto" not in inside and after.count("w-auto") == 2 and SHORT not in after
