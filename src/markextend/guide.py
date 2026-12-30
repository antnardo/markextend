"""The help for writers, written in the dialect it explains: a page, a short list, and a cheat sheet.

A site has it rendered by its own renderer, so the examples look as its texts do. What
depends on something the site may not offer stands between ``<!-- if: name -->`` and
``<!-- end -->``, and is left out when the site does not. Each is alone on its line around
whole lines; around a piece of a line, both are in it, with the punctuation that goes with
the piece.
"""

import re
from collections.abc import Collection, Sequence
from importlib.resources import files

__all__ = ["OPTIONAL", "guide_source"]

#: What a part of the guide may depend on, besides the headings.
OPTIONAL = frozenset({"math", "code", "notes", "images", "pj", "pdf", "videos"})
_PART = re.compile(r"^<!-- if: (\w+) -->\n(.*?)^<!-- end -->\n", re.MULTILINE | re.DOTALL)
_PIECE = re.compile(r"<!-- if: (\w+) -->(.*?)<!-- end -->")
_OWN_SECTION = {"fr": "Sur ce site", "en": "On this site"}

#: The whole help, on the repository, at the version installed: the page must describe what the site renders.
_PAGE = "https://github.com/antnardo/markextend/blob/v{version}/docs/WRITING_{language}.md"
#: The last line of the cheat sheet, and what it adds when it leads to that page, not to one of the site.
_MORE = {
    "fr": (
        "**Aide complète** : [toute la syntaxe](<{address}>)",
        ", dont ce site peut n'offrir qu'une partie",
    ),
    "en": ("**Full help**: [the whole syntax](<{address}>)", ", of which this site may offer only a part"),
}


def _link(language: str, more: str | bool) -> str:
    from markextend import __version__  # not at the top: the package imports this module first

    line, caution = _MORE[language]
    if more is True:
        address = _PAGE.format(version=__version__, language=language.upper())
        return f"- {line.format(address=address)}{caution}\n"
    if not more:
        return ""
    if re.search(r"[<>\\\s]", more):
        raise ValueError(f"an address has no space, '<', '>' or backslash, got {more!r}")
    return f"- {line.format(address=more)}\n"


def guide_source(
    language: str = "fr",
    offered: Collection[str] = OPTIONAL,
    *,
    short: bool = False,
    cheatsheet: bool = False,
    headings: bool = True,
    extra: Sequence[str] = (),
    more: str | bool = True,
    level: int = 1,
) -> str:
    """The Markdown of the help, ``"fr"`` or ``"en"``.

    :param offered: the parts to keep among :data:`OPTIONAL`.
    :param short: the list to keep at hand, without headings, instead of the page.
    :param cheatsheet: a few lines of examples, for who knows Markdown, instead of the page.
    :param headings: tell how to write a heading; not for a field that has none.
    :param extra: what the site adds, a line of Markdown each: they end the list of the
        short guide or of the cheat sheet, and make the last section of the page.
    :param more: where the last line of the cheat sheet leads: the whole help on the repository
        of the package, an address of the site, or nowhere with ``False``.
    :param level: the level of the title of the page, whose sections are one below.
    """
    if language not in _OWN_SECTION:
        raise ValueError(f"the guide is in 'fr' or 'en', not {language!r}")
    if not 1 <= level <= 5:
        raise ValueError(f"the title of the guide is at a level from 1 to 5, not {level}")
    if isinstance(extra, str):
        raise TypeError("extra is a list of lines, not a string")
    if short and cheatsheet:
        raise ValueError("the guide is either short or a cheat sheet")
    kept = {*offered, *(["headings"] if headings else [])}
    length = "short_" if short else "cheatsheet_" if cheatsheet else ""
    source = files("markextend").joinpath(f"guide_{length}{language}.md").read_text(encoding="utf-8")
    for condition in (_PART, _PIECE):
        source = condition.sub(lambda part: part[2] if part[1] in kept else "", source)
    if extra:
        # The lines after the first are indented, to stay in their item.
        items = "".join("- " + line.strip().replace("\n", "\n  ") + "\n" for line in extra)
        source += items if length else f"\n## {_OWN_SECTION[language]}\n\n{items}"
    if cheatsheet:
        source += _link(language, more)
    return re.sub(r"^(?=##? )", "#" * (level - 1), source, flags=re.MULTILINE)
