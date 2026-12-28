"""The script that has KaTeX typeset the formulas and applies the colours given by their code.

It is one file, the same for every site: what differs from one to the next, the macros and
the events that announce a new text, is written on the ``<script>`` tag.
"""

from importlib.resources import files

__all__ = ["script"]


def script() -> str:
    """The JavaScript, to be written once in a file of the site and loaded after KaTeX."""
    return files("markextend").joinpath("markextend.js").read_text(encoding="utf-8")
