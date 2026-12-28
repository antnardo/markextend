"""A page that shows a text: python examples/page.py [text.md] > page.html

It holds everything a site has to do: a renderer kept for all its texts, where images and
files are found, a viewer for the PDFs, the style sheet, and the script that has KaTeX
typeset the formulas and sets the colours given once. Without a text, it shows the guide.
"""

import sys
from html import escape
from pathlib import Path

from markextend import PdfRequest, Renderer, Theme, from_root, guide_source, stylesheet

THEME = Theme("doc-")
RENDERER = Renderer(THEME, link=from_root)

IMAGES = {"setup.png": "/media/setup.png"}
FILES = {"report.pdf": "/media/report.pdf"}

KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.22/dist"
SCRIPT = """
document.querySelectorAll(".math").forEach((node) => {
  if (node.querySelector(".math")) return;  // the wrapper: only the innermost is a formula
  katex.render(node.textContent, node, {
    displayMode: node.classList.contains("affichee"), throwOnError: false, trust: false,
  });
});
document.querySelectorAll("[data-couleur]").forEach((node) => {
  node.style.color = node.dataset.couleur;
});
"""


def viewer(pdf: PdfRequest) -> str:
    """What the site returns goes into the page as it stands: it escapes the writer's words."""
    title = escape(pdf.title or pdf.name)
    return f'<object data="{escape(pdf.address)}#page={pdf.page}" type="application/pdf">{title}</object>\n'


def page(text: str) -> str:
    body = RENDERER.render(text, images=IMAGES, tags={"pj": FILES, "pdf": FILES}, pdf_viewer=viewer)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>markextend</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="{KATEX}/katex.min.css">
<style>{stylesheet(THEME)}</style></head>
<body><main class="doc">{body}</main>
<script src="{KATEX}/katex.min.js"></script><script>{SCRIPT}</script></body></html>
"""


if __name__ == "__main__":
    if len(sys.argv) > 1:
        print(page(Path(sys.argv[1]).read_text(encoding="utf-8")))
    else:
        print(page(guide_source("en")))
