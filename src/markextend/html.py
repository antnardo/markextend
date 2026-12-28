"""The HTML of what CommonMark does not have: blocks of classes, formulas, images, tables that scroll.

Formulas come out as ``<span class="math">`` or ``<span class="math affichee">`` (displayed)
holding the escaped LaTeX, for KaTeX to typeset in the browser from the text of the node.
Nothing is evaluated here. markdown-it calls these functions with its renderer first.
"""

from collections.abc import Sequence
from typing import Any
from urllib.parse import unquote

from markdown_it.common.utils import escapeHtml
from markdown_it.renderer import RendererHTML
from markdown_it.token import Token
from markdown_it.utils import EnvType, OptionsDict

from markextend.attributes import block_attributes
from markextend.models import job_of, resolve
from markextend.names import IMAGE_NAMES

__all__ = ["RENDER_RULES"]

Tokens = Sequence[Token]


def _block(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    if tokens[idx].nesting != 1:
        return "</div>\n"
    attributes = block_attributes(tokens[idx].info, job_of(env).theme)
    return "<div" + "".join(f' {key}="{escapeHtml(value)}"' for key, value in attributes.items()) + ">\n"


def _formula(latex: str, *, displayed: bool) -> str:
    return f'<span class="math{" affichee" if displayed else ""}">{escapeHtml(latex)}</span>'


def _math_inline(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    return f'<span class="math inline">{_formula(tokens[idx].content.strip(), displayed=False)}</span>'


def _math_in_paragraph(
    renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType
) -> str:
    """``$$…$$`` in the middle of a paragraph: a ``span``, since a ``p`` cannot hold a ``div``."""
    return _formula(tokens[idx].content, displayed=True)


def _math_block(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    return f'<div class="math block">\n{_formula(tokens[idx].content.strip(), displayed=True)}\n</div>\n'


def _math_numbered(
    renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType
) -> str:
    theme = job_of(env).theme
    formula = _formula(tokens[idx].content, displayed=True)
    number = f'<span class="{theme.own("etiquette")}">({escapeHtml(tokens[idx].info)})</span>'
    return f'<div class="{theme.own("equation")}">{formula}{number}</div>\n'


def _image(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    """An image the site knows; any other, and any address of the web, gives way to its caption."""
    token, job = tokens[idx], job_of(env)
    name, _, settings = str(token.attrGet("src") or "").partition("#")
    alt = renderer.renderInlineAsText(token.children or [], options, env)
    # markdown-it has percent-encoded the accents and spaces of the name.
    address = resolve(job.images, unquote(name)) or resolve(job.images, name)
    if not address:
        return f"<em>{escapeHtml(alt or name)}</em>"
    words = (word.strip().lower() for word in settings.split(","))
    asked = [IMAGE_NAMES[word] for word in words if word in IMAGE_NAMES]
    title = token.attrGet("title")
    css = job.theme.image(["", *(() if title else asked)])
    if name.lower().endswith(".svg"):
        css += " schema"  # a drawing, often black on nothing: a dark theme gives it a white ground
    image = f'<img class="{css}" src="{escapeHtml(address)}" alt="{escapeHtml(alt)}" loading="lazy">'
    if not title:
        return image
    # spans, which a paragraph can hold, where figure and figcaption would close it
    figure = " ".join(filter(None, [job.theme.own("figure"), job.theme.image(asked)]))
    caption = f'<span class="{job.theme.own("legende")}">{escapeHtml(str(title))}</span>'
    return f'<span class="{figure}">{image}{caption}</span>'


def _table_open(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    css = "table-responsive" if job_of(env).theme.bootstrap else "table-scroll"
    return f'<div class="{css}">' + renderer.renderToken(tokens, idx, options, env)


def _table_close(renderer: RendererHTML, tokens: Tokens, idx: int, options: OptionsDict, env: EnvType) -> str:
    return renderer.renderToken(tokens, idx, options, env) + "</div>\n"


#: The kind of token → the function that writes it.
RENDER_RULES: dict[str, Any] = {
    "container_classes_open": _block,
    "container_classes_close": _block,
    "math_inline": _math_inline,
    "math_inline_double": _math_in_paragraph,
    "math_block": _math_block,
    "math_block_label": _math_numbered,
    "image": _image,
    "table_open": _table_open,
    "table_close": _table_close,
}
