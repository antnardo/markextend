import re

from markextend import Renderer, script
from markextend.videos import Video


def test_it_looks_for_what_the_renderer_writes():
    html = Renderer(videos=True).render(
        '$$x$$ (1)\n\n[a]{color="#c62828"}\n\n[[video:https://youtu.be/abcdefghijk]]'
    )
    assert 'class="math affichee"' in html and "data-couleur=" in html
    assert re.search(r'<figure [^>]*data-lecteur="[^>]*data-titre="[^>]*>\n<div [^>]*hidden><button ', html)
    assert '"figure[data-lecteur] > div[hidden]"' in script() and '"data-titre"' in script()
    assert '".math"' in script() and '"affichee"' in script() and '"[data-couleur]"' in script()


def test_it_loads_the_players_that_the_renderer_gives_and_no_other():
    (listed,) = re.findall(r"const players = \[(.*?)\]", script())
    given = {Video(site, "1").player.split("/", 3)[2] for site in ("YouTube", "Vimeo")}
    assert set(re.findall(r'"https://([^"/]+)"', listed)) == given
    assert "innerHTML" not in script() and script().count(".src =") == 1


def test_it_needs_nothing_a_strict_policy_refuses():
    assert not re.search(r"\beval\b|new Function|innerHTML|setAttribute\(\"style", script())
