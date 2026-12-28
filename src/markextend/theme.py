"""The CSS classes the HTML carries: a prefix, and whether Bootstrap's own classes are used.

No ``style`` attribute is ever written, since a strict ``Content-Security-Policy``
refuses them: everything a writer asks for becomes a class.

A class is the site's prefix followed by a French word -- ``mx-cadre``, ``mx-equation``.
With Bootstrap, whatever Bootstrap already does takes its class instead (``text-center``,
``alert alert-info``), and the prefixed classes remain for the rest.
"""

import re
from collections.abc import Iterable
from dataclasses import dataclass

__all__ = ["Theme"]

# canonical name -> (the words that follow the prefix, Bootstrap's classes if it has them)
_TEXT: dict[str, tuple[str, str | None]] = {
    "left": ("gauche", "text-start"),
    "center": ("centre", "text-center"),
    "right": ("droite", "text-end"),
    "justify": ("justifie", None),
    "gray": ("gris", "text-body-secondary"),
    "red": ("rouge", "text-danger"),
    "green": ("vert", "text-success"),
    "blue": ("bleu", "text-primary"),
    "small": ("petit", "small"),
    "large": ("grand", None),
    "underline": ("souligne", "text-decoration-underline"),
    "mark": ("surligne", "mark"),
    "box": ("cadre", None),
    "newpage": ("saut-de-page", None),
    "samewidth": ("meme-largeur", None),
    "columns": ("colonnes", None),
    "info": ("encadre info", "alert alert-info"),
    "tip": ("encadre astuce", "alert alert-success"),
    "warning": ("encadre attention", "alert alert-warning"),
    "danger": ("encadre danger", "alert alert-danger"),
}
_IMAGE: dict[str, tuple[str, str | None]] = {
    "": ("img", "img-fluid"),
    "25": ("img-25", "w-25"),
    "50": ("img-50", "w-50"),
    "75": ("img-75", "w-75"),
    "full": ("img-100", "w-100"),
    "center": ("img-centre", "d-block mx-auto"),
    "left": ("img-gauche", "float-start me-3 mb-2"),
    "right": ("img-droite", "float-end ms-3 mb-2"),
}

_PREFIX = re.compile(r"[A-Za-z][A-Za-z0-9_-]*")


@dataclass(frozen=True, slots=True)
class Theme:
    """How a site names its CSS classes.

    :param prefix: what the package's own classes start with, dash included.
    :param bootstrap: write Bootstrap 5's classes wherever it has one.
    """

    prefix: str = "mx-"
    bootstrap: bool = False

    def __post_init__(self) -> None:
        # It goes into attributes and into a style sheet as it stands.
        if not _PREFIX.fullmatch(self.prefix):
            raise ValueError(f"a prefix is made of letters, digits, '-' and '_', got {self.prefix!r}")

    def own(self, words: str) -> str:
        """The package's own classes: ``encadre info`` → ``mx-encadre mx-info``."""
        return " ".join(self.prefix + word for word in words.split())

    def text(self, names: Iterable[str]) -> str:
        """The classes of canonical names, in the order given, each once."""
        return self._join(_TEXT[name] for name in names)

    def image(self, names: Iterable[str]) -> str:
        """The classes of an image's settings; the empty name is the image itself."""
        return self._join(_IMAGE[name] for name in names)

    def _join(self, pairs: Iterable[tuple[str, str | None]]) -> str:
        found: list[str] = []
        for words, bootstrap in pairs:
            found += (bootstrap if self.bootstrap and bootstrap else self.own(words)).split()
        return " ".join(dict.fromkeys(found))
