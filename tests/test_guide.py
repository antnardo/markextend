import re

import pytest

from markextend import Renderer, guide_source
from markextend.guide import OPTIONAL
from markextend.names import NAMES


@pytest.mark.parametrize("language", ["fr", "en"])
class TestGuide:
    def test_every_class_it_names_exists(self, language):
        source = guide_source(language)
        named = re.findall(r"(?:\{| )\.([a-zé]+)(?=[ }])", source) + re.findall(
            r"^:::+ ([a-zé]+)", source, re.M
        )
        assert named and set(named) <= set(NAMES)

    def test_it_shows_every_class(self, language):
        source = guide_source(language)
        words = set(re.findall(r"[a-zé]+", " ".join(re.findall(r"`[^`\n]+`", source))))
        assert {NAMES[word] for word in words if word in NAMES} == set(NAMES.values())

    def test_what_the_site_does_not_offer_is_left_out(self, language):
        source = guide_source(language, ())
        assert "$$" not in source and "[[" not in source and "![" not in source and "<!--" not in source
        assert len(re.findall("^## ", guide_source(language), re.M)) == len(
            re.findall("^## ", source, re.M)
        ) + len(OPTIONAL)

    def test_a_renderer_offers_what_it_does(self, language):
        assert "math block" not in Renderer(math=False).guide(language)
        html = Renderer(highlight=True).guide(language, images=False, tags=["pj"])
        assert 'class="mx-equation"' in html and "[[pj:" in html and '<span class="nb">print</span>' in html
        assert "[[pdf:" not in html and "![" not in html and "&lt;!--" not in html


def test_another_language_is_refused():
    with pytest.raises(ValueError, match="'fr' or 'en'"):
        guide_source("de")
