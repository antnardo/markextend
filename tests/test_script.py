import re

from markextend import Renderer, script


def test_it_looks_for_what_the_renderer_writes():
    html = Renderer().render('$$x$$ (1)\n\n[a]{color="#c62828"}')
    assert 'class="math affichee"' in html and "data-couleur=" in html
    assert '".math"' in script() and '"affichee"' in script() and '"[data-couleur]"' in script()


def test_it_needs_nothing_a_strict_policy_refuses():
    assert not re.search(r"\beval\b|new Function|innerHTML|setAttribute\(\"style", script())
