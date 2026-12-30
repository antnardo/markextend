"""The parser, assembled once for a site, and the texts it renders.

The dialect is CommonMark with tables and strikethrough, the ``dollarmath``, ``container``
and ``attrs`` plugins of mdit-py-plugins, set as ``reportlab_layout.markdown`` sets them:
a page and a PDF cut the same text the same way. Raw HTML is off, so a tag someone types
shows as text, and markdown-it itself refuses ``javascript:`` links.

``$$…$$`` displays a formula wherever it stands, as in LaTeX: people write it on the line
that follows a sentence, without a blank line, and the paragraph must not read a dollar,
an inline formula and another dollar.
"""

import re
from collections.abc import Callable, Mapping, Sequence
from typing import Any

from markdown_it import MarkdownIt
from markdown_it.rules_core import StateCore
from mdit_py_plugins.attrs import attrs_plugin
from mdit_py_plugins.container import container_plugin
from mdit_py_plugins.dollarmath import dollarmath_plugin

from markextend.attributes import span_attributes
from markextend.guide import guide_source
from markextend.html import RENDER_RULES
from markextend.models import JOB, Job, PdfViewer, Resolver, TokenRule, job_of
from markextend.notes import LANGUAGES, id_prefix, link_notes_back, read_notes
from markextend.tables import dress_tables
from markextend.tags import show_pdfs, tags_to_links
from markextend.theme import Theme
from markextend.videos import place_videos, read_videos

__all__ = ["Renderer"]

#: A last line without content or line break, such as the ``>`` that ends a quotation. Several versions
#: of markdown-it-py and mdit-py-plugins read one character past it when it closes a table. Only such a
#: text gets its line break: elsewhere it would show in a code block left open.
_EMPTY_LAST_LINE = re.compile(r"[\n\r][ \t>]*>[ \t]*\Z")


def _site_rules(state: StateCore) -> None:
    for rule in job_of(state.env).rules:
        rule(state)


def _links_in_new_tabs(state: StateCore) -> None:
    """For the cheat sheet, folded beside a text being written: following its link must not lose the text."""
    for token in state.tokens:
        for child in token.children or ():
            if child.type == "link_open":
                child.attrs |= {"target": "_blank", "rel": "noopener"}


def _dress_spans(state: StateCore) -> None:
    theme = job_of(state.env).theme
    for token in state.tokens:
        for child in token.children or ():
            if child.type == "span_open":
                child.attrs = dict(span_attributes(child.attrs, theme))


def _highlighter() -> Callable[[str, str, str], str]:
    try:
        from pygments import highlight
        from pygments.formatters import HtmlFormatter
        from pygments.lexers import get_lexer_by_name
        from pygments.util import ClassNotFound
    except ImportError as error:
        raise ImportError('highlight=True needs Pygments: pip install "markextend[code]"') from error

    def colour(code: str, language: str, attributes: str) -> str:
        """Classes, never styles. An empty answer has markdown-it write the code escaped."""
        try:
            lexer = get_lexer_by_name(language) if language else None
        except ClassNotFound:
            lexer = None
        if lexer is None:
            return ""
        return f'<pre class="code"><code>{highlight(code, lexer, HtmlFormatter(nowrap=True))}</code></pre>'

    return colour


class Renderer:
    """Renders the texts of a site. Build one and keep it: it holds no state of a text.

    :param theme: the names of the CSS classes.
    :param math: read ``$…$`` and ``$$…$$``; off, a dollar is a dollar.
    :param highlight: colour the fenced code whose language is known; needs ``markextend[code]``.
    :param notes: read the footnotes, ``[^1]`` and ``[^1]: The source.``; off by default, since
        a page of several texts then has to give each a ``notes_prefix``.
    :param videos: read ``[[video:address#t=1m30|caption]]``, a video of YouTube or Vimeo that loads
        on a click; off by default, since the page then needs the script, and a policy that lets
        the two players in.
    :param typographer: ``(c)`` → ©, ``...`` → …, ``--`` → –.
    :param link: corrects the address of each link the writer typed, once markdown-it has
        accepted it; :func:`~markextend.from_root` is one. It is not called for tags.
    :param link_class: the class of the links that tags give.
    """

    def __init__(
        self,
        theme: Theme | None = None,
        *,
        math: bool = True,
        highlight: bool = False,
        typographer: bool = False,
        notes: bool = False,
        videos: bool = False,
        link: Callable[[str], str] | None = None,
        link_class: str = "piece-jointe",
    ) -> None:
        self.theme = theme or Theme()
        self._math, self._highlight, self._notes, self._videos = math, highlight, notes, videos
        self._link, self._link_class = link, link_class
        self._parser = self._assemble(typographer)

    def _assemble(self, typographer: bool) -> MarkdownIt:
        options: dict[str, Any] = {"html": False, "linkify": False, "typographer": typographer}
        if self._highlight:
            options["highlight"] = _highlighter()
        parser = MarkdownIt("commonmark", options)
        parser.enable(["table", "strikethrough"])
        if typographer:
            parser.enable("replacements")
        if self._math:
            dollarmath_plugin(parser, allow_space=True, double_inline=True)
        container_plugin(parser, "classes", validate=lambda info, markup: True)
        attrs_plugin(parser, after=(), spans=True)
        if self._notes:
            read_notes(parser)
        if self._videos:
            read_videos(parser)
        for kind, rule in RENDER_RULES.items():
            parser.add_render_rule(kind, rule)
        # The order matters: the site's rules see the links that tags gave, and the tables
        # are measured on the words left to read.
        parser.core.ruler.push("markextend_links", self._correct_links)
        if self._videos:
            parser.core.ruler.push("markextend_videos", place_videos)
        parser.core.ruler.push("markextend_pdfs", show_pdfs)
        parser.core.ruler.push("markextend_tags", tags_to_links)
        parser.core.ruler.push("markextend_site", _site_rules)
        parser.core.ruler.push("markextend_tables", dress_tables)
        parser.core.ruler.push("markextend_spans", _dress_spans)
        if self._notes:
            parser.core.ruler.push("markextend_notes_back", link_notes_back)
        return parser

    def _correct_links(self, state: StateCore) -> None:
        if self._link is None:
            return
        for token in state.tokens:
            for child in token.children or ():
                if child.type == "link_open" and (href := child.attrGet("href")) is not None:
                    child.attrSet("href", self._link(str(href)))

    def render(
        self,
        text: str | None,
        *,
        images: Resolver | None = None,
        tags: Mapping[str, Resolver] | None = None,
        pdf_viewer: PdfViewer | None = None,
        rules: Sequence[TokenRule] = (),
        notes_prefix: str = "",
        language: str = "fr",
        video_players: bool = True,
    ) -> str:
        """The HTML of a text, safe to put in a page as it stands.

        :param images: the name of an image → its address. An unknown name shows the
            caption; no address of the web is ever loaded.
        :param tags: the tags of this text, ``{"pj": files, "pdf": files}``: the word
            before the colon → what resolves the names after it. A word that is not
            there is not a tag, and stays as typed.
        :param pdf_viewer: writes the viewer of a ``[[pdf:…]]`` alone in its paragraph.
            Without one -- in a feed, say -- it is a link like the others.
        :param rules: markdown-it core rules of the site, run after the tags.
        :param notes_prefix: what the identifiers of the footnotes start with, such as the
            number of the text in the site: two texts of a page must not share it. Any
            string is safe. Without one, it is the prefix of the theme.
        :param language: ``"fr"`` or ``"en"``, for the labels of the footnotes that a screen
            reader says, and for the words around a video. Nothing else here has words of its own.
        :param video_players: show a ``[[video:…]]`` alone in its paragraph. Without -- in a feed,
            say -- it is a link like the others. It counts only on a renderer that reads videos.
        """
        if language not in LANGUAGES:
            raise ValueError(f"the labels are in 'fr' or 'en', not {language!r}")
        source = text or ""
        if _EMPTY_LAST_LINE.search(source):
            source += "\n"
        env = self._env(images, tags, pdf_viewer, rules, id_prefix(notes_prefix), language, video_players)
        return str(self._parser.render(source, env))

    def render_inline(
        self,
        text: str | None,
        *,
        images: Resolver | None = None,
        tags: Mapping[str, Resolver] | None = None,
        rules: Sequence[TokenRule] = (),
    ) -> str:
        """The same for a line -- a title, a cell -- without a paragraph around it.

        A line has no place for footnotes: ``[^1]`` stays as typed.
        """
        return str(self._parser.renderInline(text or "", self._env(images, tags, None, rules)))

    def guide(
        self,
        language: str = "fr",
        *,
        short: bool = False,
        cheatsheet: bool = False,
        images: bool = True,
        tags: Sequence[str] = ("pj", "pdf"),
        headings: bool = True,
        extra: Sequence[str] = (),
        more: str | bool = True,
        level: int = 1,
    ) -> str:
        """The help for writers, as this renderer shows it, without what the site does not offer.

        :param images: whether the field takes images.
        :param tags: the tags it takes, among ``"pj"`` and ``"pdf"``.

        The others are those of :func:`~markextend.guide_source`.
        """
        offered = {*tags, *(["images"] if images else [])}
        offered |= {
            name
            for name, on in (
                ("math", self._math),
                ("code", self._highlight),
                ("notes", self._notes),
                ("videos", self._videos),
            )
            if on
        }
        return self.render(
            guide_source(
                language,
                offered,
                short=short,
                cheatsheet=cheatsheet,
                headings=headings,
                extra=extra,
                more=more,
                level=level,
            ),
            rules=[_links_in_new_tabs] if cheatsheet else (),
            language=language,
        )

    def _env(
        self,
        images: Resolver | None,
        tags: Mapping[str, Resolver] | None,
        pdf_viewer: PdfViewer | None,
        rules: Sequence[TokenRule],
        notes_prefix: str = "",
        language: str = "fr",
        video_players: bool = True,
    ) -> dict[str, Any]:
        job = Job(
            self.theme,
            images,
            tags or {},
            self._link_class,
            pdf_viewer,
            tuple(rules),
            notes_prefix,
            language,
            video_players,
        )
        return {JOB: job}
