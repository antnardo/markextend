"""The help page for writers, written in the dialect it explains.

A site has it rendered by its own renderer, so the examples look as its texts do. A
section that depends on something the site may not offer says so under its heading, in a
comment; it is left out when the site does not.
"""

import re
from collections.abc import Collection
from importlib.resources import files

__all__ = ["OPTIONAL", "guide_source"]

#: What a section may depend on.
OPTIONAL = frozenset({"math", "code", "images", "pj", "pdf"})
_CONDITION = re.compile(r"<!-- if: (\w+) -->\n\n")


def guide_source(language: str = "fr", offered: Collection[str] = OPTIONAL) -> str:
    """The Markdown of the help page, ``"fr"`` or ``"en"``, with the sections that ``offered`` allows."""
    if language not in ("fr", "en"):
        raise ValueError(f"the guide is in 'fr' or 'en', not {language!r}")
    source = files("markextend").joinpath(f"guide_{language}.md").read_text(encoding="utf-8")
    kept = []
    for section in re.split(r"^(?=## )", source, flags=re.MULTILINE):
        condition = _CONDITION.search(section)
        if condition is None or condition[1] in offered:
            kept.append(_CONDITION.sub("", section))
    return "".join(kept)
