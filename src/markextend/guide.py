"""The help for writers, written in the dialect it explains: a page, and a short list to keep at hand.

A site has it rendered by its own renderer, so the examples look as its texts do. What
depends on something the site may not offer stands between ``<!-- if: name -->`` and
``<!-- end -->``, each alone on its line, and is left out when the site does not.
"""

import re
from collections.abc import Collection, Sequence
from importlib.resources import files

__all__ = ["OPTIONAL", "guide_source"]

#: What a part of the guide may depend on, besides the headings.
OPTIONAL = frozenset({"math", "code", "images", "pj", "pdf"})
_PART = re.compile(r"^<!-- if: (\w+) -->\n(.*?)^<!-- end -->\n", re.MULTILINE | re.DOTALL)
_OWN_SECTION = {"fr": "Sur ce site", "en": "On this site"}


def guide_source(
    language: str = "fr",
    offered: Collection[str] = OPTIONAL,
    *,
    short: bool = False,
    headings: bool = True,
    extra: Sequence[str] = (),
    level: int = 1,
) -> str:
    """The Markdown of the help, ``"fr"`` or ``"en"``.

    :param offered: the parts to keep among :data:`OPTIONAL`.
    :param short: the list to keep at hand, without headings, instead of the page.
    :param headings: tell how to write a heading; not for a field that has none.
    :param extra: what the site adds, a line of Markdown each: they end the list of the
        short guide, and make the last section of the page.
    :param level: the level of the title of the page, whose sections are one below.
    """
    if language not in _OWN_SECTION:
        raise ValueError(f"the guide is in 'fr' or 'en', not {language!r}")
    if not 1 <= level <= 5:
        raise ValueError(f"the title of the guide is at a level from 1 to 5, not {level}")
    if isinstance(extra, str):
        raise TypeError("extra is a list of lines, not a string")
    kept = {*offered, *(["headings"] if headings else [])}
    name = f"guide_{'short_' if short else ''}{language}.md"
    source = files("markextend").joinpath(name).read_text(encoding="utf-8")
    source = _PART.sub(lambda part: part[2] if part[1] in kept else "", source)
    if extra:
        # The lines after the first are indented, to stay in their item.
        items = "".join("- " + line.strip().replace("\n", "\n  ") + "\n" for line in extra)
        source += items if short else f"\n## {_OWN_SECTION[language]}\n\n{items}"
    return re.sub(r"^(?=##? )", "#" * (level - 1), source, flags=re.MULTILINE)
