"""The words of the dialect: what a writer may put after ``:::``, in ``{.…}`` or after the ``#`` of an image.

Each word leads to one *canonical* name, in English; the French and English words are
equals, and so are the accented and unaccented spellings, because a writer types
whichever comes first. The first fourteen canonical names are those that
``reportlab_layout.markdown`` defines, so that a text means the same on a page and in
a PDF.

What a canonical name looks like is not decided here but in :mod:`markextend.theme`.
"""

from collections.abc import Mapping
from types import MappingProxyType

__all__ = ["BLOCK_ONLY", "IMAGE_NAMES", "NAMES"]

_WORDS: dict[str, tuple[str, ...]] = {
    "left": ("gauche",),
    "center": ("centre",),
    "right": ("droite",),
    "justify": ("justifie", "justifié"),
    "gray": ("gris",),
    "red": ("rouge",),
    "green": ("vert",),
    "blue": ("bleu",),
    "small": ("petit",),
    "large": ("grand",),
    "underline": ("souligne", "souligné"),
    "mark": ("surligne", "surligné"),
    "box": ("cadre",),
    "newpage": ("nouvellepage",),
    "samewidth": ("memelargeur", "mêmelargeur"),
    "columns": ("colonnes",),
    "info": ("note",),
    "tip": ("astuce",),
    "warning": ("attention",),
    "danger": (),
}

#: Every word a writer may use for a class, and the canonical name it stands for.
NAMES: Mapping[str, str] = MappingProxyType(
    {word: name for name, others in _WORDS.items() for word in (name, *others)}
)

#: The canonical names that act on whole blocks; inside a line they are ignored.
BLOCK_ONLY = frozenset(
    {"left", "center", "right", "justify", "box", "newpage", "samewidth", "columns"}
    | {"info", "tip", "warning", "danger"}
)

#: The settings of an image, ``![…](name.png#50,centre)``: a share of the width, a place.
IMAGE_NAMES: Mapping[str, str] = MappingProxyType(
    {
        "25": "25",
        "50": "50",
        "75": "75",
        "full": "full",
        "pleine": "full",
        "center": "center",
        "centre": "center",
        "left": "left",
        "gauche": "left",
        "right": "right",
        "droite": "right",
    }
)
