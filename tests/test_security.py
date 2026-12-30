"""Whatever is typed, only the tags and attributes of this list come out.

A list of what is allowed, checked on the HTML as a browser would read it, rather than a
search for the attacks one thinks of.
"""

import re
from html.parser import HTMLParser

import pytest

from corpus import HOSTILE, TEXTS
from markextend import Renderer, Theme, from_root

ALLOWED = {
    "a": {"href", "title", "class"},
    "img": {"class", "src", "alt", "loading"},
    "span": {"class", "data-couleur"},
    "div": {"class", "data-couleur"},
    "code": {"class"},
    "pre": {"class"},
    "table": {"class"},
    "th": {"class"},
    "td": {"class"},
    "ol": {"start"},
}
#: What footnotes add, on a renderer that reads them.
OF_NOTES = {
    "a": {"href", "class", "role", "aria-label"},
    "sup": {"class", "id"},
    "section": {"class", "role", "aria-label"},
    "li": {"id"},
}
#: What videos add.
OF_VIDEOS = {
    "figure": {"class", "data-lecteur", "data-titre"},
    "figcaption": set(),
    "div": {"class", "hidden"},
    "button": {"type", "class"},
}
BARE = "p br hr em strong s ul li blockquote thead tbody tr h1 h2 h3 h4 h5 h6"
ALLOWED |= {tag: set() for tag in BARE.split()}
ADDRESS = re.compile(r"(?:https?:|mailto:)|(?![a-z][a-z0-9+.-]*:)", re.IGNORECASE)


class Audit(HTMLParser):
    def __init__(self, more=None):
        super().__init__()
        self.faults, self.images, self.ids, self.targets, self.players = [], [], [], [], []
        self.allowed = ALLOWED | {tag: ALLOWED.get(tag, set()) | names for tag, names in (more or {}).items()}

    def handle_starttag(self, tag, attrs):
        if tag not in self.allowed:
            self.faults.append(tag)
            return
        given = dict(attrs)
        self.faults += [f"{tag} {name}" for name in given if name not in self.allowed[tag]]
        if tag != "code" and not re.fullmatch(r"[\w -]*", given.get("class") or ""):
            self.faults.append(f"{tag} class={given['class']}")
        if not re.fullmatch(r"#?\w*", given.get("data-couleur") or ""):
            self.faults.append(f"{tag} data-couleur={given['data-couleur']}")
        if "href" in given and not ADDRESS.match(given["href"]):
            self.faults.append(given["href"])
        if tag == "img":
            self.images.append(given["src"])
        if "data-lecteur" in given:
            self.players.append(given["data-lecteur"])
        if "id" in given:
            self.ids.append(given["id"])
        if (given.get("href") or "").startswith("#"):
            self.targets.append(given["href"][1:])


RENDERERS = {
    "plain": Renderer(),
    "everything": Renderer(Theme("x-", bootstrap=True), highlight=True, typographer=True, link=from_root),
    "no_formulas": Renderer(math=False),
}


@pytest.mark.parametrize("name", RENDERERS)
@pytest.mark.parametrize("text", [*HOSTILE, *TEXTS.values()])
def test_only_known_tags_and_attributes_come_out(name, text):
    files = {"c.pdf": "/files/c.pdf"}
    audit = Audit()
    audit.feed(RENDERERS[name].render(text, images={"a.png": "/a.png"}, tags={"pj": files, "pdf": files}))
    audit.close()
    assert audit.faults == []
    assert set(audit.images) <= {"/a.png"}


@pytest.mark.parametrize("text", HOSTILE)
def test_a_line_is_as_safe_as_a_text(text):
    audit = Audit()
    audit.feed(RENDERERS["plain"].render_inline(text))
    audit.close()
    assert audit.faults == [] and audit.images == []


def test_a_language_name_stays_in_its_class(plain):
    assert plain.render('```x"onclick="y\nz\n```').startswith('<pre><code class="language-x&quot;onclick=')


def test_the_address_the_site_gives_is_escaped(plain):
    html = plain.render("![x](a) [[pj:b]]", images={"a": '/a?x="&y'}, tags={"pj": {"b": '/b?x="&y'}})
    assert 'src="/a?x=&quot;&amp;y"' in html and 'href="/b?x=&quot;&amp;y"' in html


@pytest.mark.parametrize("text", [*HOSTILE, *TEXTS.values()])
def test_a_note_is_as_safe_as_the_text(text):
    note = "\n".join("    " + line for line in text.splitlines())
    files = {"c.pdf": "/files/c.pdf"}
    audit = Audit(OF_NOTES)
    html = Renderer(notes=True, highlight=True).render(
        f"A fact[^n].\n\n[^n]:\n{note}\n",
        images={"a.png": "/a.png"},
        tags={"pj": files, "pdf": files},
        notes_prefix="\"><script>alert(1)</script> x='",
    )
    audit.feed(html)
    audit.close()
    assert audit.faults == [] and set(audit.images) <= {"/a.png"}
    assert len(audit.ids) == 2 and all(re.fullmatch(r"[\w-]+", ident) for ident in audit.ids)


@pytest.mark.parametrize(
    "text", [*HOSTILE, *TEXTS.values(), "https://youtube.com@example.org/watch?v=abcdefghijk"]
)
@pytest.mark.parametrize(
    "tag", ["[[video:{}]]", "[[video:https://youtu.be/abcdefghijk|{}]]", "a [[video:{}|b]]"]
)
def test_a_video_is_as_safe_as_the_text(tag, text):
    audit = Audit(OF_VIDEOS)
    audit.feed(Renderer(videos=True).render(tag.format(text), images={"a.png": "/a.png"}))
    audit.close()
    assert audit.faults == [] and set(audit.images) <= {"/a.png"}
    assert set(audit.players) <= {"https://www.youtube-nocookie.com/embed/abcdefghijk?autoplay=1"}


@pytest.mark.parametrize("name", ['"><script>', "<b>", "a'b", "&quot;", "constructor"])
def test_the_name_of_a_note_never_comes_out(name):
    html = Renderer(notes=True).render(f"A[^{name}].\n\n[^{name}]: B.")
    assert html.count("[1]") == 1 and name not in html
