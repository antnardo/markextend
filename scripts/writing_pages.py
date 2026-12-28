"""Write docs/WRITING_FR.md and docs/WRITING_EN.md, the help for writers as GitHub can show it.

The cheat sheet links to them. They say what the long help of the package says, from which
they are made, but GitHub reads neither ``:::`` nor ``[words]{.red}``: each example keeps its
source, and its result becomes the nearest thing GitHub has, or says in words what it does.

    uv run python scripts/writing_pages.py
"""

import re
from pathlib import Path

from markextend import guide_source

DOCS = Path(__file__).parent.parent / "docs"

_NOTICE = {
    "fr": "[English](WRITING_EN.md)\n\n"
    "Cette page décrit toute la syntaxe ; un site peut n'en offrir qu'une partie. GitHub ne montre\n"
    "ni les couleurs, ni les cadres, ni les blocs : le résultat y est approché, ou décrit entre\n"
    "parenthèses.\n",
    "en": "[Français](WRITING_FR.md)\n\n"
    "This page describes the whole syntax; a site may offer only a part of it. GitHub shows\n"
    "neither the colours, nor the frames, nor the blocks: the result is approximate here, or\n"
    "described in brackets.\n",
}
_ALERTS = {
    "info": "NOTE",
    "astuce": "TIP",
    "tip": "TIP",
    "attention": "WARNING",
    "warning": "WARNING",
    "danger": "CAUTION",
}
_CODE = re.compile(r"^(`{3,})\w*\n.*?^\1$|(`+)(?!`).+?(?<!`)\2(?!`)", re.MULTILINE | re.DOTALL)
_BOX = re.compile(r"^::: (\w+)\n(.*?)\n:::$", re.MULTILINE | re.DOTALL)
_CENTRED_FRAME = re.compile(
    r"^::: \{\.cent(?:re|er) \.(?:cadre|box)\}\n(.*?)\n:::$", re.MULTILINE | re.DOTALL
)
_WORDS = re.compile(r"\[([^\]]+)\]\{((?:\.\w+ ?)+)\}")
_NUMBERED = re.compile(r"^\$\$(.+)\$\$ \((\w+)\)$", re.MULTILINE)


def _alert(box: re.Match[str]) -> str:
    return f"> [!{_ALERTS[box[1]]}]\n> " + box[2].replace("\n", "\n> ")


def _described(words: re.Match[str]) -> str:
    return f"{words[1]} *({', '.join(words[2].replace('.', '').split())})*"


def writing_page(language: str) -> str:
    """The long help, its results turned into what GitHub shows."""
    kept: list[str] = []

    def put_away(code: re.Match[str]) -> str:
        kept.append(code[0])
        return f"\0{len(kept) - 1}\0"

    text = _CODE.sub(put_away, guide_source(language))  # the examples stay as they are
    text = _CENTRED_FRAME.sub(r'<table align="center"><tr><td>\1</td></tr></table>', text)
    text = _BOX.sub(_alert, text)
    text = _WORDS.sub(_described, text)
    # not \tag, which GitHub typesets as a table squeezed into one column
    text = _NUMBERED.sub(r"$$\1 \\qquad (\2)$$", text)
    text = re.sub(r"\0(\d+)\0", lambda place: kept[int(place[1])], text)
    title, rest = text.split("\n", 1)
    return f"{title}\n\n{_NOTICE[language]}{rest.rstrip()}\n"


if __name__ == "__main__":
    for language in ("fr", "en"):
        (DOCS / f"WRITING_{language.upper()}.md").write_text(writing_page(language), encoding="utf-8")
