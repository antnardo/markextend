"""Picture the examples of docs/WRITING_FR.md and docs/WRITING_EN.md as the package renders them.

GitHub reads neither ``:::`` nor ``[words]{.red}``, so its own rendering of those pages could
not show what an example gives. Each ``markdown`` block followed by an ``<img>`` is rendered
here with the default style sheet, in Chrome, and saved under the name that the page gives.
``docs/images/examples.json`` keeps a digest of what was pictured: a test compares it with
the pages, and says when to run this again.

    npm pack katex && tar xzf katex-*.tgz
    uv run --with playwright --extra code python scripts/writing_images.py package/dist
"""

import json
import re
import sys
from hashlib import sha256
from pathlib import Path

from markextend import Renderer, script, stylesheet

__all__ = ["DOCS", "PAGES", "digests", "examples"]

DOCS = Path(__file__).parent.parent / "docs"
PAGES = ("WRITING_FR.md", "WRITING_EN.md")

_EXAMPLE = re.compile(r'^(`{3,})markdown\n(.*?)\n\1\n\n<img src="([^"]+)"', re.MULTILINE | re.DOTALL)
_PENDULUM = (
    "data:image/svg+xml,"
    "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 160 130'"
    " fill='none' stroke='%23333' stroke-width='2'>"
    "<path d='M30 12H130' stroke-width='4'/><path d='M80 12V118' stroke-dasharray='5 5' stroke='%23999'/>"
    "<path d='M80 12L122 100'/><circle cx='122' cy='100' r='11' fill='%231565c0'/></svg>"
)
_PAGE_STYLE = """
body { margin: 0; background: #fff; color: #1f2328; font: 16px/1.5 -apple-system, "Segoe UI", sans-serif }
.mx { box-sizing: border-box; width: 680px; padding: 14px 20px; border: 1px solid #d0d7de }
.mx:not([hidden]) { display: flow-root }
.mx[hidden] { display: none }
.mx > :first-child { margin-top: 0 } .mx > :last-child { margin-bottom: 0 }
.mx pre { padding: 10px 12px; background: #f6f8fa } .mx blockquote { margin-inline: 0 }
"""


def examples(page: str) -> dict[str, str]:
    """The picture of each example, as the page names it, and its source."""
    return {picture: source for _, source, picture in _EXAMPLE.findall((DOCS / page).read_text("utf-8"))}


def digests() -> dict[str, str]:
    """What the pictures depend on: the source of the example and the style sheet."""
    sheet = stylesheet()
    return {
        picture: sha256((source + sheet).encode()).hexdigest()[:16]
        for page in PAGES
        for picture, source in examples(page).items()
    }


def _document(katex: Path) -> str:
    from pygments.formatters import HtmlFormatter

    renderer = Renderer(highlight=True, notes=True, videos=True)
    files = {"pj": lambda name: f"#{name}", "pdf": lambda name: f"#{name}"}

    def rendered(source: str, picture: str) -> str:
        language = "fr" if picture.endswith("-fr.png") else "en"
        return renderer.render(
            source, images=lambda _: _PENDULUM, tags=files, notes_prefix=picture, language=language
        )

    parts = [
        f'<div class="mx" id="{picture}">{rendered(source, picture)}</div>'
        for page in PAGES
        for picture, source in examples(page).items()
    ]
    styles = stylesheet() + HtmlFormatter(style="default").get_style_defs(".code") + _PAGE_STYLE
    return (
        '<!DOCTYPE html><meta charset="utf-8">'
        f'<link rel="stylesheet" href="{(katex / "katex.min.css").as_uri()}">'
        f"<style>{styles}</style>{''.join(parts)}"
        f'<script src="{(katex / "katex.min.js").as_uri()}"></script><script>{script()}</script>'
    )


def main(katex: Path) -> None:
    from playwright.sync_api import sync_playwright

    (DOCS / "images").mkdir(exist_ok=True)
    source = katex / "writing_images.html"  # beside KaTeX, whose fonts a file: page may then load
    source.write_text(_document(katex), encoding="utf-8")
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel="chrome")
        page = browser.new_page(viewport={"width": 1000, "height": 900}, device_scale_factor=2)
        page.goto(source.as_uri())
        page.evaluate("document.querySelectorAll('img').forEach(image => image.loading = 'eager')")
        page.evaluate("document.fonts.ready")
        page.wait_for_function("[...document.images].every(image => image.complete)")
        if page.locator(".katex-error").count() or not page.locator(".katex").count():
            raise SystemExit("KaTeX is missing, or refused a formula")
        for picture in digests():
            # alone on the page: an example added above another would shift it by part of a pixel
            page.evaluate(
                "one => document.querySelectorAll('.mx').forEach(each => { each.hidden = each.id !== one })",
                picture,
            )
            page.locator(f'[id="{picture}"]').screenshot(path=DOCS / picture)
        browser.close()
    source.unlink()
    (DOCS / "images" / "examples.json").write_text(json.dumps(digests(), indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main(Path(sys.argv[1]).resolve())
