# markextend

[![CI](https://github.com/antnardo/markextend/actions/workflows/ci.yml/badge.svg)](https://github.com/antnardo/markextend/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/markextend.svg)](https://pypi.org/project/markextend/)
[![Python](https://img.shields.io/pypi/pyversions/markextend.svg)](https://pypi.org/project/markextend/)
[![License MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/antnardo/markextend/blob/main/LICENSE)

Let the people who write on your site centre a block, colour a word, frame a warning,
number a formula, size an image and link a file, all in Markdown. markextend turns their
text into HTML that you can put in a page as it stands, even under a strict
`Content-Security-Policy`.

## The goal

Plain Markdown has no way to centre a line or to set an image at half width. The usual
answer is to allow raw HTML, then to clean it: a sanitiser to configure, `style`
attributes that a strict policy refuses, and writers who have to know HTML.

markextend adds the few things that are missing to the Markdown itself, and never lets
HTML through.

```python
from markextend import Renderer

renderer = Renderer()
print(renderer.render("""
::: warning
The answer is [wrong]{.red}: $E = mc^2$.
:::

![The setup](setup.png#50,center)
""", images={"setup.png": "/media/42.png"}))
```

```html
<div class="mx-encadre mx-attention">
<p>The answer is <span class="mx-rouge">wrong</span>: <span class="math inline"><span class="math">E = mc^2</span></span>.</p>
</div>
<p><img class="mx-img mx-img-50 mx-img-centre" src="/media/42.png" alt="The setup" loading="lazy"></p>
```

The package gives you this HTML, a style sheet for its classes, a script for its
formulas and videos, and a help page for your writers. Where the images and files are, who may see
them and how a PDF is shown stay with your site.

## The means

1. **One parser.** [markdown-it-py](https://github.com/executablebooks/markdown-it-py)
   reads the text, as CommonMark, with raw HTML off: a tag someone types shows as text.
2. **A closed list of words.** `red`, `box` or `warning` lead to a CSS class. A word that
   is not in the list does nothing, and no attribute is ever copied from the text.
3. **Classes, never styles.** A `style` attribute would be refused by a strict policy;
   everything is a class, with the prefix you choose, or Bootstrap's where it has one.
4. **Names, never addresses.** A writer cites `setup.png`; your site says where it is, or
   that it does not know it. No image is ever loaded from elsewhere.
5. **Formulas left to the browser.** They come out escaped, in a `span` that KaTeX reads.

## Installation

```bash
pip install markextend
```

Python 3.11 or later. It brings `markdown-it-py` and `mdit-py-plugins`, which read the
text. To colour the code blocks, `pip install "markextend[code]"` adds Pygments.

It does not depend on a web framework.

## What writers can type

| Typed | Effect |
| --- | --- |
| `::: center` … `:::` | a block, centred; also `left`, `right`, `justify`, `box`, `columns`, `newpage` |
| `::: {.small .gray}` … `:::` | a block with several classes |
| `::: info` … `:::` | a box; also `tip`, `warning`, `danger` |
| `[words]{.red}` | words; also `green`, `blue`, `gray`, `small`, `large`, `underline`, `mark` |
| `[words]{color="#c62828"}` | another colour |
| `::: samewidth` … `:::` | all the tables inside take the same width |
| `$x^2$`, `$$x^2$$`, `$$x^2$$ (1)` | a formula, displayed, numbered |
| `![caption](name.png#50,center "Title")` | an image: its width, its place, a title under it |
| `[[pj:name.zip\|words]]` | a link to a file |
| `[[pdf:name.pdf#page=3\|Title]]` | a PDF shown in the page |
| `[[video:address#t=1m30\|Caption]]` | a YouTube or Vimeo video, loaded on a click, where the site [turns them on](#the-videos) |
| `a fact[^1]`, and `[^1]: The source.` on its line | a footnote, where the site [turns them on](#the-footnotes) |

Each word has a French equal (`centre`, `rouge`, `cadre`, `attention`…); the
[documentation](https://github.com/antnardo/markextend/blob/main/docs/DOC.md) lists them
all.

## In a site

Build one renderer and keep it: it holds nothing of a text, and serves every thread.

```python
from markextend import Renderer, Theme, from_root

renderer = Renderer(
    Theme("doc-", bootstrap=True),  # doc-cadre, but text-center and alert-info
    link=from_root,                 # docs/12 → /docs/12, www.example.org → https://…
)

print(renderer.render(
    "::: box\nSee [[pj:report.pdf|the report]] and [the rules](docs/12).\n:::",
    tags={"pj": {"report.pdf": "/media/7"}},
))
```

```html
<div class="doc-cadre">
<p>See <a href="/media/7" class="piece-jointe">the report</a> and <a href="/docs/12">the rules</a>.</p>
</div>
```

`images` and each of the `tags` take a mapping, or a function that returns `None` for a
name it does not know. The name is then written in italics, without a link.

### The footnotes

```python
renderer = Renderer(notes=True)
renderer.render(
    "A fact[^1].\n\n[^1]: The source.",
    notes_prefix="article-12",  # two texts of a page must not share their identifiers
    language="en",  # of the labels a screen reader says
)
```

The notes come at the end of the text, with links both ways. They read well without the
style sheet, in a feed for instance.

### The videos

```python
renderer = Renderer(videos=True)
renderer.render("[[video:https://www.youtube.com/watch?v=abcdefghijk|The demonstration]]", language="en")
```

A video of YouTube or Vimeo, alone in its paragraph, becomes a frame with a button and a
link. Nothing is asked of these sites before the click, not even a picture. In a sentence,
without JavaScript, or with `video_players=False` for a feed, it is a plain link.

The page needs the [style sheet](#the-style-sheet) and the [script](#the-script), and its
`Content-Security-Policy` has to let the two players in:

```text
frame-src https://www.youtube-nocookie.com https://player.vimeo.com
```

### The style sheet

```bash
markextend css --prefix doc- > static/doc.css
```

It applies inside an element of class `doc`, the prefix without its dash; `--scope` sets
another selector. The colours are custom properties, which follow Bootstrap's and its
dark theme when the page has it.

### The script

```bash
markextend js > static/markextend.js
```

Loaded after [KaTeX](https://katex.org), which your site serves, the script typesets the
formulas. It also applies the colours given by their code and plays the videos, without
KaTeX if the site has no formulas. Macros and texts loaded later are
[settings of its tag](https://github.com/antnardo/markextend/blob/main/docs/DOC.md#formulas-in-the-page).
[`examples/page.py`](https://github.com/antnardo/markextend/blob/main/examples/page.py)
writes a whole page.

### The help for writers

`renderer.guide("fr")` or `renderer.guide("en")` gives the HTML of a page that explains
the syntax to writers, rendered as their texts are. With `short=True`, it is a list to
keep at hand, small enough to fold under a text field:

```python
renderer.guide(
    "en",
    short=True,
    images=False,  # this field takes no images,
    tags=(),  # no files,
    headings=False,  # and no headings
    extra=["**Drafts**: only you see them."],  # a line of your own
)
```

For writers who know Markdown and look for the syntax, `cheatsheet=True` gives six lines
of examples instead, with the same options, and a link to the
[whole help](https://github.com/antnardo/markextend/blob/main/docs/WRITING_EN.md);
`more="/help/"` links to a page of yours, `more=False` to none. None of the three
mentions what your site does not offer.

## Limits

- The dialect is closed: no way to add a class of your own to it yet.
- The CSS classes are French words after the prefix (`doc-cadre`, `doc-gris`), whichever
  language the writer uses.
- A colour given by its code, `{color=…}`, shows only once the script has run, since a
  policy that refuses styles refuses it in the HTML.
- Footnotes are off unless asked: a page of several texts then has to give each a prefix.
- Videos are those of YouTube and Vimeo only, and off unless asked: they need the script,
  and a policy that lets their players in.
- The HTML a PDF viewer returns goes into the page as it stands: escaping it is up to
  your site.

## Development

```bash
uv sync --group dev
uv run ruff format src tests examples scripts
uv run ruff check src tests examples scripts
uv run mypy
uv run pytest -q
```

## License

MIT
