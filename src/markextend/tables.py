"""Tables without a ``style`` attribute, and tables of a same width under ``::: samewidth``.

markdown-it writes the alignment of a column as a style; a class takes its place. Each
table sits in a ``div`` that scrolls sideways rather than overflow the page.

A table is as wide as its content. Several tables in a row then all differ, which looks
careless when they show the same columns: under ``::: samewidth`` they take the whole
width, and their short columns -- a year, a date -- stay narrow, so that the rest goes to
the column that needs it. CSS alone cannot tell which columns are short.
"""

from collections.abc import Sequence
from dataclasses import dataclass

from markdown_it.rules_core import StateCore
from markdown_it.token import Token

from markextend.attributes import block_names
from markextend.models import job_of
from markextend.theme import Theme

__all__ = ["dress_tables"]

# A column none of whose cells, heading included, is longer than this many characters is short.
_SHORT = 12
_ALWAYS_LONG = 10_000


@dataclass(frozen=True, slots=True)
class _Column:
    heading: str
    length: int


def _cell_length(cell: Token) -> int:
    """The characters one reads in a cell, not the address of its links; an image is always long."""
    children = cell.children or ()
    if any(child.type == "image" for child in children):
        return _ALWAYS_LONG
    return sum(len(child.content) for child in children)


def _columns(tokens: Sequence[Token], start: int) -> list[_Column]:
    """The columns of the table that opens at ``start``."""
    columns: list[_Column] = []
    rank = 0
    for index in range(start, len(tokens)):
        token = tokens[index]
        if token.type == "table_close":
            break
        if token.type == "tr_open":
            rank = 0
        elif token.type == "inline":
            length = _cell_length(token)
            if tokens[index - 1].type == "th_open":
                columns.append(_Column(token.content.strip(), length))
            else:
                columns[rank] = _Column(columns[rank].heading, max(columns[rank].length, length))
            rank += 1
    return columns


def _short_columns(tables: dict[int, list[_Column]]) -> dict[int, frozenset[int]]:
    """The ranks of the short columns of each table of a block.

    Columns of a same heading are measured together, to look alike from one table to the
    next. The longest column of a table is never short: it takes what is left.
    """
    by_heading: dict[str, int] = {}
    for columns in tables.values():
        for column in columns:
            by_heading[column.heading] = max(by_heading.get(column.heading, 0), column.length)
    short = {}
    for start, columns in tables.items():
        lengths = [by_heading[column.heading] for column in columns]
        longest = lengths.index(max(lengths))
        short[start] = frozenset(
            rank for rank, length in enumerate(lengths) if length <= _SHORT and rank != longest
        )
    return short


def _same_width(tokens: Sequence[Token]) -> dict[int, frozenset[int]]:
    """The tables under ``::: samewidth``: the rank of their first token → their short columns."""
    found: dict[int, frozenset[int]] = {}
    blocks: list[bool] = []  # the ``:::`` blocks open here: does this one ask for a same width?
    tables: dict[int, list[_Column]] = {}
    for index, token in enumerate(tokens):
        if token.type == "container_classes_open":
            blocks.append("samewidth" in block_names(token.info))
        elif token.type == "container_classes_close":
            blocks.pop()
            if not any(blocks):
                found.update(_short_columns(tables))
                tables = {}
        elif token.type == "table_open" and any(blocks):
            tables[index] = _columns(tokens, index)
    return found


def _table_class(theme: Theme, same_width: bool) -> str:
    if theme.bootstrap:
        width = "" if same_width else "w-auto "
        return f"table table-sm table-bordered {width}{theme.own('tableau')}"
    return theme.own("tableau") if same_width else ""


def dress_tables(state: StateCore) -> None:
    """Core rule: classes on the tables and their cells, in place of styles."""
    theme = job_of(state.env).theme
    same_width = _same_width(state.tokens)
    short: frozenset[int] = frozenset()
    rank = 0
    for index, token in enumerate(state.tokens):
        if token.type == "table_open":
            if css := _table_class(theme, index in same_width):
                token.attrSet("class", css)
            short = same_width.get(index, frozenset())
        elif token.type == "tr_open":
            rank = 0
        elif token.type in ("th_open", "td_open"):
            classes = []
            side = str(token.attrs.pop("style", "")).removeprefix("text-align:").strip()
            if side in ("left", "center", "right"):
                classes.append(theme.text([side]))
            if rank in short:
                classes.append(theme.own("colonne-courte"))
            rank += 1
            if classes:
                token.attrSet("class", " ".join(classes))
