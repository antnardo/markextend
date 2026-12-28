"""What ``::: {.small .gray}`` and ``[words]{.red}`` may put on a tag: known classes and a checked colour.

markdown-it's ``attrs`` plugin copies any attribute a writer types, ``onclick`` included.
Rather than list what is dangerous, nothing goes through: the words are read here, looked
up in :data:`markextend.names.NAMES`, and the attributes are written afresh.
"""

import re
from collections.abc import Mapping

from markextend.names import BLOCK_ONLY, NAMES
from markextend.theme import Theme

__all__ = ["block_attributes", "block_names", "span_attributes"]

# The look-behind starts a match at the beginning of a word only: without it, a long word
# that no "=" follows is read again from each of its letters.
_ATTRIBUTE = re.compile(r"""(?<![\w-])([\w-]+)=("[^"]*"|'[^']*'|\S+)""")
_COLOUR = re.compile(r"#(?:[0-9a-fA-F]{3}|[0-9a-fA-F]{6})|[a-zA-Z]{3,20}")


def _class_names(words: str, *, inline: bool = False) -> list[str]:
    """The canonical names in ``center``, ``.center .gray``; what is unknown or ``#ident`` is left out."""
    names = [NAMES.get(word.lstrip(".").lower()) for word in words.split() if not word.startswith("#")]
    return [name for name in names if name is not None and not (inline and name in BLOCK_ONLY)]


def _without_attributes(info: str) -> tuple[str, dict[str, str]]:
    text = info.replace("{", " ").replace("}", " ")
    given = {key: value.strip("\"'") for key, value in _ATTRIBUTE.findall(text)}
    return _ATTRIBUTE.sub(" ", text), given


def block_names(info: str) -> list[str]:
    """The canonical names on the opening line of a ``:::`` block."""
    return _class_names(_without_attributes(info)[0])


def block_attributes(info: str, theme: Theme) -> dict[str, str]:
    """The attributes of a ``:::`` block, from what follows the colons."""
    words, given = _without_attributes(info)
    return _safe_attributes(_class_names(words), given.get("color", ""), theme)


def span_attributes(given: Mapping[str, str | int | float], theme: Theme) -> dict[str, str]:
    """The attributes of ``[words]{…}``, from those the plugin has read."""
    names = _class_names(str(given.get("class", "")), inline=True)
    return _safe_attributes(names, str(given.get("color", "")), theme)


def _safe_attributes(names: list[str], colour: str, theme: Theme) -> dict[str, str]:
    """``class`` and ``data-couleur``, never anything else.

    A colour cannot be a class, and a ``style`` would be refused by the page's policy: it
    goes in a data attribute, which a script applies through the CSSOM.
    """
    attributes = {"class": theme.text(names)} if names else {}
    if _COLOUR.fullmatch(colour.strip()):
        attributes["data-couleur"] = colour.strip()
    return attributes
