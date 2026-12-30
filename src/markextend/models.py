"""What a site hands over with a text, and what travels with the text through the parser."""

from collections.abc import Callable, Mapping
from dataclasses import dataclass, field
from typing import Any

from markdown_it.rules_core import StateCore

from markextend.theme import Theme

__all__ = ["JOB", "Job", "PdfRequest", "PdfViewer", "Resolver", "TokenRule", "job_of", "resolve"]

#: The key of the job in markdown-it's ``env``.
JOB = "markextend"

#: Where a name leads: a mapping, or a function that returns ``None`` for a name it does not know.
Resolver = Mapping[str, str] | Callable[[str], str | None]

#: A markdown-it core rule of the site's own, run on the tokens of the text.
TokenRule = Callable[[StateCore], None]


@dataclass(frozen=True, slots=True)
class PdfRequest:
    """A PDF to show in the page: ``[[pdf:name#page=3|Title]]``, alone in its paragraph.

    ``address`` is what the site's resolver answered for ``name``. Nothing here is
    escaped: ``name`` and ``title`` are the writer's words.
    """

    address: str
    name: str
    title: str
    page: int


#: Writes the HTML of a viewer. Its result goes into the page as it stands.
PdfViewer = Callable[[PdfRequest], str]


def resolve(resolver: Resolver | None, name: str) -> str | None:
    if resolver is None:
        return None
    return resolver.get(name) if isinstance(resolver, Mapping) else resolver(name)


@dataclass(frozen=True, slots=True)
class Job:
    """One text being rendered. It rides in markdown-it's ``env``, so that a single parser, built
    once, serves every text and every thread."""

    theme: Theme
    images: Resolver | None = None
    tags: Mapping[str, Resolver] = field(default_factory=dict)
    link_class: str = ""
    pdf_viewer: PdfViewer | None = None
    rules: tuple[TokenRule, ...] = ()
    notes_prefix: str = ""
    language: str = "fr"
    video_players: bool = True


def job_of(env: Mapping[str, Any]) -> Job:
    """The job of the text being rendered."""
    job: Job = env[JOB]
    return job
