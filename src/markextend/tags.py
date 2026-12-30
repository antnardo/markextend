"""``[[pj:report.pdf|the report]]``: files a text cites by name, and PDFs it shows.

The writer gives a name, never an address: the site answers with the address, or says it
does not know the name -- which is also how it hides a file from a reader. An unknown
name is written in italics, so that the sentence still reads.

The tags are looked for in the tokens, once the text is parsed: a tag inside code stays
code, and what surrounds it cannot break out of it.
"""

import re

from markdown_it.rules_core import StateCore
from markdown_it.token import Token

from markextend.models import Job, PdfRequest, job_of, resolve

__all__ = ["link_or_words", "show_pdfs", "tags_to_links"]

_TAG = re.compile(r"\[\[([\w-]+):([^\[\]|]+?)(?:#page=(\d{1,4}))?(?:\|([^\[\]]*))?\]\]")
_VIEWER = "markextend_viewer"


def _text(content: str) -> Token:
    return Token("text", "", 0, content=content)


def link_or_words(address: str | None, words: str, css: str) -> list[Token]:
    """A link, or its words in italics when it leads nowhere."""
    if address is None:
        return [Token("em_open", "em", 1, markup="*"), _text(words), Token("em_close", "em", -1, markup="*")]
    attributes: dict[str, str | int | float] = {"href": address, "class": css}
    return [Token("link_open", "a", 1, attrs=attributes), _text(words), Token("link_close", "a", -1)]


def _link(found: re.Match[str], job: Job) -> list[Token]:
    name = found[2].strip()
    words = (found[4] or "").strip() or name
    address = resolve(job.tags[found[1]], name)
    if address is not None and found[3] and "#" not in address:
        address += f"#page={int(found[3])}"  # an address that has its own anchor keeps it
    return link_or_words(address, words, job.link_class)


def _with_links(content: str, job: Job) -> list[Token]:
    out: list[Token] = []
    end = 0
    for found in _TAG.finditer(content):
        if found[1] not in job.tags:
            continue  # not a tag of this site: plain text
        if before := content[end : found.start()]:
            out.append(_text(before))
        out += _link(found, job)
        end = found.end()
    if rest := content[end:]:
        out.append(_text(rest))
    return out


def tags_to_links(state: StateCore) -> None:
    """Core rule: every tag of the site, in a line, becomes a link."""
    job = job_of(state.env)
    if not job.tags:
        return
    for token in state.tokens:
        if token.children is None:
            continue
        children: list[Token] = []
        for child in token.children:
            if child.type == "text" and "[[" in child.content:
                children += _with_links(child.content, job)
            else:
                children.append(child)
        token.children = children


def show_pdfs(state: StateCore) -> None:
    """Core rule: ``[[pdf:name]]`` alone in its paragraph gives way to the site's viewer."""
    job = job_of(state.env)
    if job.pdf_viewer is None or "pdf" not in job.tags:
        return
    out: list[Token] = []
    for token in state.tokens:
        if token.type == "paragraph_close" and out and out[-1].meta.get(_VIEWER):
            continue
        found = _TAG.fullmatch(token.content.strip()) if token.type == "inline" else None
        if found and found[1] == "pdf" and out[-1].type == "paragraph_open":
            name = found[2].strip()
            address = resolve(job.tags["pdf"], name)
            if address is not None:
                request = PdfRequest(address, name, (found[4] or "").strip(), int(found[3] or 1))
                out[-1] = Token("html_block", "", 0, content=job.pdf_viewer(request), meta={_VIEWER: True})
                continue
        out.append(token)
    state.tokens = out
