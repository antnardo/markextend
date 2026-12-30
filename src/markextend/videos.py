"""``[[video:address#t=1m30|caption]]``: a video of YouTube or Vimeo, which loads on a click.

Of the address typed, only the identifier and the start are kept, once checked; the addresses
of the player and of the link are built again from them, so nothing typed ever reaches them.

Before the click, the page asks nothing of these sites, not even a picture: the frame is empty,
and the script of the package puts the player in it. Without the script, the frame stays hidden
and the link of the caption leads to the video.

The tag is read in the line, before emphasis and typography, and not in the finished text as
``[[pj:…]]`` is: an identifier may hold ``_`` and ``--``, which these would take for theirs.
"""

import re
from collections.abc import Sequence
from dataclasses import dataclass
from urllib.parse import parse_qs, urlsplit

from markdown_it import MarkdownIt
from markdown_it.common.utils import escapeHtml
from markdown_it.renderer import RendererHTML
from markdown_it.rules_core import StateCore
from markdown_it.rules_inline import StateInline
from markdown_it.token import Token
from markdown_it.utils import EnvType, OptionsDict

from markextend.models import job_of
from markextend.tags import link_or_words

__all__ = ["Video", "place_videos", "read_video", "read_videos"]

_TAG = re.compile(r"\[\[video:([^\[\]|]+)(?:\|([^\[\]]*))?\]\]")
_TOKEN = "markextend_video"

_YOUTUBE = "YouTube"
_VIMEO = "Vimeo"
_IDENTIFIERS = {_YOUTUBE: re.compile(r"[A-Za-z0-9_-]{11}"), _VIMEO: re.compile(r"[0-9]{1,12}")}
_YOUTUBE_PATH = re.compile(r"/(?:embed|live|shorts)/([^/]+)")
_VIMEO_PATH = re.compile(r"(?:/video)?/([^/]+)(?:/([^/]+))?")
_VIMEO_KEY = re.compile(r"(?:[0-9a-f]{6,20})?")
_DURATION = re.compile(r"(?:(\d{1,2})h)?(?:(\d{1,3})m)?(?:(\d{1,5})s?)?", re.ASCII)


@dataclass(frozen=True, slots=True)
class _Words:
    """What shows on the page. ``{}`` is the name of the site."""

    title: str
    play: str
    watch: str
    unknown: str


_WORDS = {
    "fr": _Words(
        "Vidéo {}",
        "Lire la vidéo sur {}",
        "Voir sur {}",
        "Vidéo non reconnue. Il faut l'adresse d'une vidéo de YouTube ou de Vimeo, "
        "avec au besoin un départ (#t=1m30) :",
    ),
    "en": _Words(
        "{} video",
        "Play the video on {}",
        "Watch on {}",
        "Unknown video. It takes the address of a YouTube or Vimeo video, with an optional start (#t=1m30):",
    ),
}


@dataclass(frozen=True, slots=True)
class Video:
    """A video that was recognised. ``key`` is that of an unlisted Vimeo video; ``start`` is in seconds."""

    site: str
    identifier: str
    key: str = ""
    start: int = 0

    @property
    def page(self) -> str:
        """Its page on the site."""
        if self.site == _YOUTUBE:
            start = f"&t={self.start}s" if self.start else ""
            return f"https://www.youtube.com/watch?v={self.identifier}{start}"
        key = f"/{self.key}" if self.key else ""
        start = f"#t={self.start}s" if self.start else ""
        return f"https://vimeo.com/{self.identifier}{key}{start}"

    @property
    def player(self) -> str:
        """Its player, which starts by itself: the reader has just clicked for that."""
        if self.site == _YOUTUBE:
            start = f"&start={self.start}" if self.start else ""
            return f"https://www.youtube-nocookie.com/embed/{self.identifier}?autoplay=1{start}"
        key = f"&h={self.key}" if self.key else ""
        start = f"#t={self.start}s" if self.start else ""
        return f"https://player.vimeo.com/video/{self.identifier}?autoplay=1&dnt=1{key}{start}"


def read_video(address: str) -> Video | None:
    """The video that an address copied from its site leads to, or ``None``."""
    address = address.strip()
    # urlsplit drops line breaks and tabs without a word: they are refused before it.
    if not re.fullmatch(r"https?://[!-~]+", address):
        return None
    try:
        parts = urlsplit(address)
        query = parse_qs(parts.query, max_num_fields=20)
    except ValueError:
        return None
    key = ""
    # The whole host, port and user included: "youtube.com@example.org" is not one of them.
    match parts.netloc.lower():
        case "youtu.be":
            site, identifier = _YOUTUBE, parts.path[1:]
        case "youtube.com" | "www.youtube.com" | "m.youtube.com" | "www.youtube-nocookie.com":
            path = _YOUTUBE_PATH.fullmatch(parts.path)
            site, identifier = _YOUTUBE, path[1] if path else ""
            if parts.path == "/watch":
                identifier = _only(query, "v")
        case "vimeo.com" | "www.vimeo.com" | "player.vimeo.com":
            path = _VIMEO_PATH.fullmatch(parts.path)
            site, identifier = _VIMEO, path[1] if path else ""
            key = (path and path[2]) or _only(query, "h")
        case _:
            return None
    start = _start(parts.fragment, query)
    if start is None or not _IDENTIFIERS[site].fullmatch(identifier) or not _VIMEO_KEY.fullmatch(key):
        return None
    return Video(site, identifier, key, start)


def _only(query: dict[str, list[str]], name: str) -> str:
    values = query.get(name, [])
    return values[0] if len(values) == 1 else ""


def _start(anchor: str, query: dict[str, list[str]]) -> int | None:
    """The seconds of ``#t=1m30``, else of the ``t`` or ``start`` of an address copied; ``None`` if unread."""
    if anchor and not re.match("t=.", anchor):
        return None
    typed = anchor.removeprefix("t=") or _only(query, "t") or _only(query, "start")
    found = _DURATION.fullmatch(typed)
    if found is None:
        return None
    hours, minutes, seconds = (int(number or 0) for number in found.groups())
    return hours * 3600 + minutes * 60 + seconds


def _read_tag(state: StateInline, silent: bool) -> bool:
    """Inline rule: the tag, whole, becomes one token; what it turns into depends on what is around it."""
    found = _TAG.match(state.src, state.pos, state.posMax)
    if not found:
        return False
    if not silent:
        token = state.push(_TOKEN, "", 0)
        token.content = found[1].strip()
        token.meta = {"caption": " ".join((found[2] or "").split())}
    state.pos = found.end()
    return True


def place_videos(state: StateCore) -> None:
    """Core rule: alone in its paragraph, a video takes the place of it; elsewhere it becomes a link."""
    job = job_of(state.env)
    out: list[Token] = []
    tokens = iter(state.tokens)
    for token in tokens:
        children = token.children or []
        if (
            job.video_players
            and [child.type for child in children] == [_TOKEN]
            and out
            and out[-1].type == "paragraph_open"
        ):
            children[0].block = True
            out[-1] = children[0]
            next(tokens)  # the end of the paragraph
            continue
        if any(child.type == _TOKEN for child in children):
            token.children = [each for child in children for each in _in_line(child, job.link_class)]
        out.append(token)
    state.tokens = out


def _in_line(token: Token, css: str) -> list[Token]:
    if token.type != _TOKEN:
        return [token]
    video = read_video(token.content)
    return link_or_words(video.page if video else None, token.meta["caption"] or token.content, css)


def _video(
    renderer: RendererHTML, tokens: Sequence[Token], idx: int, options: OptionsDict, env: EnvType
) -> str:
    job = job_of(env)
    theme, words = job.theme, _WORDS[job.language]
    typed, caption = tokens[idx].content, escapeHtml(tokens[idx].meta["caption"])
    video = read_video(typed)
    if video is None:
        said = f"{escapeHtml(words.unknown)} <code>{escapeHtml(typed)}</code>"
        return f'<div class="{theme.text(["warning"])}">\n<p>{said}</p>\n</div>\n'
    title = f"{caption} ({video.site})" if caption else words.title.format(video.site)
    button = "btn btn-primary" if theme.bootstrap else theme.own("video-bouton")
    return (
        f'<figure class="{theme.own("video")}" data-lecteur="{escapeHtml(video.player)}"'
        f' data-titre="{title}">\n'
        f'<div class="{theme.own("video-cadre")}" hidden>'
        f'<button type="button" class="{button}">{words.play.format(video.site)}</button></div>\n'
        f"<figcaption>{caption}{' — ' if caption else ''}"
        f'<a href="{escapeHtml(video.page)}">{words.watch.format(video.site)}</a></figcaption>\n'
        "</figure>\n"
    )


def read_videos(parser: MarkdownIt) -> None:
    """Have a parser read the tag. :func:`place_videos` is to be pushed with the rules of the other tags."""
    parser.inline.ruler.before("link", _TOKEN, _read_tag)
    parser.add_render_rule(_TOKEN, _video)
