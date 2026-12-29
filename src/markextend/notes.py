"""Footnotes: ``A fact[^1].`` and ``[^1]: The source.``, gathered at the end of the text.

The syntax is read by mdit-py-plugins; where the notes go and how they are numbered is
decided here. Its own rule numbers a call that stands in a note nobody calls, which leaves a
link back to nothing. Here the text is followed as a reader does: notes take their
number at their first call, those that a note calls come after, and what is never called does
not show.

The notes are placed before the rules that correct links, resolve tags and measure tables,
so that a note is treated as the rest of the text. The links back are added after them: they
are not the writer's, and a site's rules have no reason to touch them.
"""

import re
from collections.abc import Sequence
from dataclasses import dataclass
from typing import Any

from markdown_it import MarkdownIt
from markdown_it.renderer import RendererHTML
from markdown_it.rules_core import StateCore
from markdown_it.rules_inline import StateInline
from markdown_it.token import Token
from markdown_it.utils import EnvType, OptionsDict
from mdit_py_plugins.footnote import footnote_plugin

from markextend.models import job_of

__all__ = ["LANGUAGES", "id_prefix", "link_notes_back", "read_notes"]

Tokens = Sequence[Token]


@dataclass(frozen=True, slots=True)
class _Labels:
    """What a screen reader says; none of it shows on the page."""

    section: str
    call: str
    back: str
    again: str


_LABELS = {
    "fr": _Labels("Notes", "Note {}", "Retour au texte, note {}", ", appel {}"),
    "en": _Labels("Notes", "Note {}", "Back to the text, note {}", ", call {}"),
}
#: The languages that the labels of the notes exist in.
LANGUAGES = frozenset(_LABELS)


@dataclass(slots=True)
class _Note:
    """A note being called: its number, its tokens, and how many times it is called."""

    number: int
    content: list[Token]
    calls: int = 0


class _Numbering:
    """Gives each note its number, in the order in which a reader meets the calls."""

    def __init__(self, definitions: dict[str, list[Token]]) -> None:
        self._definitions = definitions
        self._by_label: dict[str, _Note] = {}
        self.notes: list[_Note] = []

    def follow(self, tokens: Tokens) -> None:
        """Number the calls of the text, then those that the notes called make in turn."""
        self._read(tokens)
        for note in self.notes:  # it grows on the way
            self._read(note.content)

    def _read(self, tokens: Tokens) -> None:
        for token in tokens:
            for child in token.children or ():
                if child.type == "footnote_ref":
                    self._call(child)

    def _call(self, token: Token) -> None:
        label = token.meta["label"]
        note = self._by_label.get(label)
        if note is None:
            note = _Note(len(self.notes) + 1, self._definitions[label])
            self._by_label[label] = note
            self.notes.append(note)
        note.calls += 1
        token.meta = {"number": note.number, "call": note.calls}


def id_prefix(given: str) -> str:
    """A prefix that is safe in an ``id``: letters, digits and ``-`` stay, any other sign becomes its code.

    Signs are not merely dropped: ``a/1`` and ``a1`` would then share their identifiers.
    """
    return re.sub(r"[^A-Za-z0-9-]", lambda sign: f"_{ord(sign[0]):x}_", given)


def _read_call(state: StateInline, silent: bool) -> bool:
    """Inline rule: ``[^name]``, for a name that has a note; anything else stays text.

    The plugin's own rule goes to the end of the text for each ``[^`` left open, a character
    at a time: half a minute on 40 KB of them, which anyone may type.
    """
    start = state.pos
    if not state.src.startswith("[^", start, state.posMax):
        return False
    end = state.src.find("]", start + 2, state.posMax)
    label = state.src[start + 2 : end]
    if end < 0 or f":{label}" not in state.env.get("footnotes", {}).get("refs", ()):
        return False
    if not silent:
        state.push("footnote_ref", "", 0).meta = {"label": label}
    state.pos = end + 1
    return True


def _take_definitions(tokens: Tokens) -> tuple[list[Token], dict[str, list[Token]]]:
    """The text without its definitions, and the tokens of each. The first of a name counts, as for links."""
    text: list[Token] = []
    definitions: dict[str, list[Token]] = {}
    open_now = [text]  # a definition can stand in another
    for token in tokens:
        if token.type == "footnote_reference_open":
            content: list[Token] = []
            definitions.setdefault(token.meta["label"], content)
            open_now.append(content)
        elif token.type == "footnote_reference_close":
            open_now.pop()
        else:
            open_now[-1].append(token)
    return text, definitions


def _place_notes(state: StateCore) -> None:
    """Core rule: the definitions leave the text, and the notes called go to its end."""
    if not state.env.get("footnotes", {}).get("refs"):
        return
    text, definitions = _take_definitions(state.tokens)
    numbering = _Numbering(definitions)
    numbering.follow(text)
    notes: list[Token] = []
    for note in numbering.notes:
        notes.append(Token("footnote_open", "li", 1, block=True, meta={"note": note}))
        notes += note.content
        notes.append(Token("footnote_close", "li", -1, block=True, meta={"note": note}))
    if notes:
        text.append(Token("footnote_block_open", "section", 1, block=True))
        text += notes
        text.append(Token("footnote_block_close", "section", -1, block=True))
    state.tokens = text


def link_notes_back(state: StateCore) -> None:
    """Core rule: each note ends on the links to its calls, in its last paragraph if it ends on one."""
    if not any(token.type == "footnote_close" for token in state.tokens):
        return
    out: list[Token] = []
    for token in state.tokens:
        if token.type == "footnote_close":
            back = Token("footnote_anchor", "", 0, meta=token.meta)
            if out[-1].type == "paragraph_close" and out[-2].type == "inline":
                out[-2].children = [*(out[-2].children or ()), back]
            else:
                out += [
                    Token("paragraph_open", "p", 1, block=True),
                    Token("inline", "", 0, children=[back]),
                    Token("paragraph_close", "p", -1, block=True),
                ]
        out.append(token)
    state.tokens = out


def _ident(env: EnvType, kind: str, number: int, call: int = 1) -> str:
    job = job_of(env)
    again = f"-{call}" if call > 1 else ""
    return f"{job.notes_prefix or job.theme.prefix.rstrip('-_')}-{kind}-{number}{again}"


def _call(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    """The number, in brackets: two calls in a row, or a reader that drops ``sup``, would make another."""
    job = job_of(env)
    number, call = tokens[idx].meta["number"], tokens[idx].meta["call"]
    label = _LABELS[job.language].call.format(number)
    return (
        f'<sup class="{job.theme.own("appel")}" id="{_ident(env, "appel", number, call)}">'
        f'<a href="#{_ident(env, "note", number)}" role="doc-noteref" aria-label="{label}">'
        f"[{number}]</a></sup>"
    )


def _section(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    """The rule is in the HTML, not in the sheet: a feed has only that to part the notes from the text."""
    if tokens[idx].nesting != 1:
        return "</ol>\n</section>\n"
    job = job_of(env)
    label = _LABELS[job.language].section
    return (
        f'<section class="{job.theme.own("notes")}" role="doc-endnotes" aria-label="{label}">\n<hr />\n<ol>\n'
    )


def _note(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    if tokens[idx].nesting != 1:
        return "</li>\n"
    return f'<li id="{_ident(env, "note", tokens[idx].meta["note"].number)}">\n'


def _back(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    job = job_of(env)
    labels, note = _LABELS[job.language], tokens[idx].meta["note"]
    links = []
    for call in range(1, note.calls + 1):
        label = labels.back.format(note.number) + (labels.again.format(call) if call > 1 else "")
        rank = f"<sup>{call}</sup>" if call > 1 else ""
        links.append(
            f' <a href="#{_ident(env, "appel", note.number, call)}" class="{job.theme.own("retour")}"'
            # U+FE0E keeps the arrow a sign of the text where a phone would draw an emoji
            f' role="doc-backlink" aria-label="{label}">\u21a9\ufe0e{rank}</a>'
        )
    return "".join(links)


_RENDER_RULES: dict[str, Any] = {
    "footnote_ref": _call,
    "footnote_block_open": _section,
    "footnote_block_close": _section,
    "footnote_open": _note,
    "footnote_close": _note,
    "footnote_anchor": _back,
}


def read_notes(parser: MarkdownIt) -> None:
    """Have a parser read the notes. :func:`link_notes_back` is to be pushed after the other core rules."""
    footnote_plugin(parser, inline=False, move_to_end=False)
    parser.inline.ruler.at("footnote_ref", _read_call)
    parser.core.ruler.after("inline", "markextend_notes", _place_notes)
    for kind, rule in _RENDER_RULES.items():
        parser.add_render_rule(kind, rule)
