"""Videos of other sites: the addresses recognised, the frame that waits for a click, the links elsewhere."""

import re
from time import perf_counter

import pytest

from corpus import HOSTILE, TEXTS
from markextend import Renderer, Theme
from markextend.videos import read_video

ID = "abcdefghijk"
YOUTUBE = f"https://www.youtube.com/watch?v={ID}"
PLAYER = f"https://www.youtube-nocookie.com/embed/{ID}?autoplay=1"
VIMEO = "https://vimeo.com/000000001"


@pytest.fixture(scope="module")
def filmed():
    return Renderer(videos=True)


class TestAddress:
    @pytest.mark.parametrize(
        "address",
        [
            YOUTUBE,
            f"http://youtube.com/watch?v={ID}",
            f"https://m.youtube.com/watch?feature=share&v={ID}&list=PL123",
            f"https://youtu.be/{ID}?si=abc_DEF",
            f"https://WWW.YouTube.com/shorts/{ID}",
            f"https://www.youtube.com/live/{ID}",
            f"https://www.youtube-nocookie.com/embed/{ID}",
        ],
    )
    def test_those_of_youtube_lead_to_one_player(self, address):
        video = read_video(address)
        assert (video.player, video.page) == (PLAYER, YOUTUBE)

    @pytest.mark.parametrize("address", [VIMEO, "https://player.vimeo.com/video/000000001"])
    def test_those_of_vimeo_do_too(self, address):
        video = read_video(address)
        assert video.player == "https://player.vimeo.com/video/000000001?autoplay=1&dnt=1"
        assert video.page == VIMEO

    @pytest.mark.parametrize(
        "end", ["vimeo.com/000000001/0123abcdef", "player.vimeo.com/video/000000001?h=0123abcdef"]
    )
    def test_an_unlisted_video_keeps_its_key(self, end):
        video = read_video(f"https://{end}")
        assert video.player.endswith("&h=0123abcdef") and video.page == f"{VIMEO}/0123abcdef"

    @pytest.mark.parametrize(
        ("end", "seconds"),
        [
            ("#t=90", 90),
            ("#t=90s", 90),
            ("#t=1m30", 90),
            ("#t=1h2m3s", 3723),
            ("&t=45s", 45),
            ("&start=45", 45),
            ("&t=45s#t=1m", 60),
        ],
    )
    def test_the_start(self, end, seconds):
        video = read_video(YOUTUBE + end)
        assert (video.player, video.page) == (f"{PLAYER}&start={seconds}", f"{YOUTUBE}&t={seconds}s")

    def test_the_start_on_vimeo(self):
        assert read_video(f"{VIMEO}#t=1m30").player.endswith("?autoplay=1&dnt=1#t=90s")

    @pytest.mark.parametrize(
        "address",
        [
            f"https://youtube.com.example.org/watch?v={ID}",
            f"https://example.org/www.youtube.com/watch?v={ID}",
            f"https://notyoutube.com/watch?v={ID}",
            f"https://youtube.com@example.org/watch?v={ID}",
            f"https://me@www.youtube.com/watch?v={ID}",
            f"https://www.youtube.com:8443/watch?v={ID}",
            f"https://www.youtube.com\\@example.org/watch?v={ID}",
            f"https://www.youtube.com./watch?v={ID}",
            f"https://www.y\u043eutube.com/watch?v={ID}",
            f"https://www.you\ttube.com/watch?v={ID}",
            f"https://www.youtube.com/watch\n?v={ID}",
            f"https://[www.youtube.com/watch?v={ID}",
            f"//www.youtube.com/watch?v={ID}",
            f"javascript://www.youtube.com/watch?v={ID}",
            "javascript:alert(1)",
            f"{YOUTUBE}&v=other_other",
            f"{YOUTUBE}x",
            f"{YOUTUBE}{'&a=1' * 30}",
            f"https://youtu.be/{ID}/../../redirect",
            "https://www.youtube.com/watch?v=..%2F..%2Fredir",
            "https://www.youtube.com/@channel",
            "https://www.youtube.com/",
            "https://vimeo.com.example.org/000000001",
            "https://vimeo.com/\u0661\u0662\u0663",
            "https://vimeo.com/channels/staffpicks",
            "https://vimeo.com/000000001/%22onload",
            "https://vimeo.com/000000001?h=%22%3E",
            "https://video.example.org/x8abc",
            f"{YOUTUBE}#t=soon",
            f"{YOUTUBE}#t=",
            f"{YOUTUBE}#page=3",
            ID,
            "",
        ],
    )
    def test_any_other_is_refused(self, address):
        assert read_video(address) is None


class TestFrame:
    def test_alone_in_its_paragraph_a_video_has_a_frame(self, filmed):
        html = filmed.render(f"before\n\n[[video:{YOUTUBE}#t=1m30|At the zoo]]\n\nafter", language="en")
        assert html == (
            "<p>before</p>\n"
            f'<figure class="mx-video" data-lecteur="{PLAYER}&amp;start=90"'
            ' data-titre="At the zoo (YouTube)">\n'
            '<div class="mx-video-cadre" hidden><button type="button" class="mx-video-bouton">'
            "Play the video on YouTube</button></div>\n"
            f'<figcaption>At the zoo — <a href="{YOUTUBE}&amp;t=90s">Watch on YouTube</a></figcaption>\n'
            "</figure>\n<p>after</p>\n"
        )

    def test_in_french_without_a_caption(self, filmed):
        html = filmed.render(f"[[video:{VIMEO}]]")
        assert 'data-titre="Vidéo Vimeo"' in html and ">Lire la vidéo sur Vimeo</button>" in html
        assert f'<figcaption><a href="{VIMEO}">Voir sur Vimeo</a></figcaption>' in html

    def test_nothing_loads_before_the_click(self, filmed):
        html = filmed.render(f"[[video:{YOUTUBE}|x]]\n\n[[video:{VIMEO}|y]]")
        assert html.count("<figure") == 2
        assert not re.search(r"<(iframe|img|link|script|video)|\s(src|style|on\w+)=", html)

    def test_an_unknown_address_says_so(self, filmed):
        html = filmed.render('[[video:https://x.org/"><script>alert(1)</script>|At the zoo]]', language="en")
        assert html.startswith('<div class="mx-encadre mx-attention">\n<p>Unknown video.')
        assert "<code>https://x.org/&quot;&gt;&lt;script&gt;alert(1)&lt;/script&gt;</code>" in html
        assert "data-lecteur" not in html and "<a " not in html

    def test_with_bootstrap_it_takes_its_classes(self):
        renderer = Renderer(Theme("doc-", bootstrap=True), videos=True)
        html = renderer.render(f"[[video:{YOUTUBE}]]\n\n[[video:none]]")
        assert 'class="btn btn-primary"' in html and 'class="alert alert-warning"' in html
        assert 'class="doc-video-cadre"' in html

    def test_in_a_list_a_quotation_and_a_note(self):
        tag = f"[[video:{YOUTUBE}|a]]"
        html = Renderer(videos=True, notes=True).render(f"- {tag}\n- b[^1]\n\n> {tag}\n\n[^1]: {tag}")
        assert html.count("<figure") == html.count("</figure>") == 3
        assert html.count("<p>") == html.count("</p>")


class TestLink:
    def test_in_a_sentence(self, filmed):
        html = filmed.render(f"See [[video:{YOUTUBE}#t=90|this film]].")
        assert html == f'<p>See <a href="{YOUTUBE}&amp;t=90s" class="piece-jointe">this film</a>.</p>\n'

    @pytest.mark.parametrize("name", ["_bcdefghi_k", "ab--cdefg--", "__abcdefg__"])
    def test_the_signs_of_an_identifier_are_not_markdown(self, name):
        html = Renderer(videos=True, typographer=True).render(
            f"See [[video:https://youtu.be/{name}|it]] _now_."
        )
        assert f'href="https://www.youtube.com/watch?v={name}"' in html and "<em>now</em>" in html

    def test_where_the_site_shows_no_player(self, filmed):
        html = filmed.render(f"[[video:{YOUTUBE}|The film]]\n\n[[video:none|Lost]]", video_players=False)
        assert html == (
            f'<p><a href="{YOUTUBE}" class="piece-jointe">The film</a></p>\n<p><em>Lost</em></p>\n'
        )

    def test_in_a_line_and_in_a_table(self, filmed):
        link = f'<a href="{YOUTUBE}" class="piece-jointe">f</a>'
        assert filmed.render_inline(f"[[video:{YOUTUBE}|f]]") == link
        assert f"<td>{link}</td>" in filmed.render(f"| a |\n| --- |\n| [[video:{YOUTUBE}\\|f]] |")

    def test_the_rules_of_the_site_see_it_but_not_its_correction_of_links(self):
        seen = []

        def rule(state):
            seen.extend(child.type for token in state.tokens for child in token.children or ())

        renderer = Renderer(videos=True, link=lambda address: "/wrong")
        assert "/wrong" not in renderer.render(f"See [[video:{YOUTUBE}|f]]", rules=[rule])
        assert seen == ["text", "link_open", "text", "link_close"]

    @pytest.mark.parametrize("text", [f"[A film]({YOUTUBE})", f"- [talk]({YOUTUBE}), 2026.", f"<{YOUTUBE}>"])
    def test_an_ordinary_link_stays_one(self, filmed, plain, text):
        assert filmed.render(text) == plain.render(text) and f'<a href="{YOUTUBE}">' in plain.render(text)

    def test_in_code_the_tag_is_code(self, filmed, plain):
        text = f"`[[video:{YOUTUBE}]]`\n\n```\n[[video:{YOUTUBE}]]\n```\n\n\\[[video:{YOUTUBE}]]"
        assert filmed.render(text) == plain.render(text)


class TestHostile:
    def test_a_caption_is_escaped(self, filmed):
        caption = '"><script>alert(1)</script> & <img src=x onerror="alert(1)">'
        html = filmed.render(f"[[video:{YOUTUBE}|{caption}]]")
        assert "<script" not in html and "<img" not in html
        assert html.count("&quot;&gt;&lt;script&gt;alert(1)&lt;/script&gt; &amp; ") == 2

    def test_a_caption_on_two_lines_is_one(self, filmed):
        assert 'data-titre="one two (YouTube)"' in filmed.render(f"[[video:{YOUTUBE}|one\ntwo]]")

    def test_an_address_on_two_lines_is_refused(self, filmed):
        assert "non reconnue" in filmed.render(f"[[video:{YOUTUBE}\n&x=1]]")

    @pytest.mark.parametrize(
        "text",
        [
            f"[[video:https://youtu.be/{'a' * 500_000}]]",
            f"[[video:{YOUTUBE}|{'<' * 200_000}]]",
            f"[[video:{YOUTUBE}#t={'9' * 200_000}]]",
            f"[[video:{YOUTUBE}|a]] " * 5_000,
            f"[[video:{YOUTUBE}|a]]\n\n" * 5_000,
            "[[video:" * 5_000,
            "[[video:a|" * 5_000,
        ],
        ids=["address", "caption", "start", "line", "paragraphs", "open", "open_caption"],
    )
    def test_a_long_text_does_not_hold_the_server(self, filmed, text):
        start = perf_counter()
        filmed.render(text)
        assert perf_counter() - start < 5


class TestOff:
    """What 0.4.0 gave, as it gave it."""

    def test_the_tag_stays_as_typed(self, plain):
        assert plain.render("[[video:https://youtu.be/abcdefghijk|a *film*]]") == (
            "<p>[[video:https://youtu.be/abcdefghijk|a <em>film</em>]]</p>\n"
        )

    def test_a_site_keeps_its_own_tag_of_that_name(self, plain):
        html = plain.render("[[video:zoo.mp4|The zoo]]", tags={"video": {"zoo.mp4": "/m/1"}})
        assert html == '<p><a href="/m/1" class="piece-jointe">The zoo</a></p>\n'

    @pytest.mark.parametrize("text", [*TEXTS.values(), *HOSTILE, "[[video:]]", "[[videos:a]]"])
    def test_a_text_without_a_video_is_the_same_either_way(self, filmed, plain, text):
        assert filmed.render(text) == plain.render(text)
