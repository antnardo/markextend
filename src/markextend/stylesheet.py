"""The style sheet that goes with a theme.

One file serves every theme, written with the default prefix: a stylesheet template
engine would be one more thing to learn, and two sheets would drift apart. Its colours
are custom properties that fall back on Bootstrap's, so it follows a site's dark theme
where there is one.
"""

import re
from importlib.resources import files

from markextend.theme import Theme

__all__ = ["stylesheet"]

_SCOPE = re.compile(r"[A-Za-z0-9_.#:-]+")


def stylesheet(theme: Theme | None = None, *, scope: str | None = None) -> str:
    """The CSS for ``theme``, to be written once in a file of the site.

    :param scope: the selector of the element that holds a rendered text; the prefix
        without its dash by default, ``.mx`` for ``mx-``.
    """
    theme = theme or Theme()
    scope = scope or "." + theme.prefix.rstrip("-_")
    if not _SCOPE.fullmatch(scope):
        raise ValueError(f"the scope is one simple selector, got {scope!r}")
    css = files("markextend").joinpath("markextend.css").read_text(encoding="utf-8")
    css = re.sub(r"(?<=[.-])mx-", theme.prefix, css)
    return re.sub(r"\.mx(?![\w-])", scope, css)
