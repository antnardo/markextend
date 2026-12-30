# markextend — reference

- [The dialect](#the-dialect)
- [Renderer](#renderer)
- [Images, tags and PDFs](#images-tags-and-pdfs)
- [Theme and CSS classes](#theme-and-css-classes)
- [The style sheet](#the-style-sheet)
- [Formulas in the page](#formulas-in-the-page)
- [Videos in the page](#videos-in-the-page)
- [Coloured code](#coloured-code)
- [The help for writers](#the-help-for-writers)
- [Addresses of links](#addresses-of-links)
- [Rules of the site](#rules-of-the-site)
- [Security](#security)
- [The same text in a PDF](#the-same-text-in-a-pdf)

## The dialect

[CommonMark](https://commonmark.org), with tables and `~~strikethrough~~`, without raw
HTML, and what follows.

### Classes

`::: name` opens a block that `:::` closes; `::: {.name .other}` gives several names. A
block inside another needs fewer colons than the outer one. `[words]{.name .other}` acts
on words. Case does not matter.

| English | French | On words |
| --- | --- | --- |
| `left` | `gauche` | no |
| `center` | `centre` | no |
| `right` | `droite` | no |
| `justify` | `justifie`, `justifié` | no |
| `gray` | `gris` | yes |
| `red` | `rouge` | yes |
| `green` | `vert` | yes |
| `blue` | `bleu` | yes |
| `small` | `petit` | yes |
| `large` | `grand` | yes |
| `underline` | `souligne`, `souligné` | yes |
| `mark` | `surligne`, `surligné` | yes |
| `box` | `cadre` | no |
| `newpage` | `nouvellepage` | no |
| `samewidth` | `memelargeur`, `mêmelargeur` | no |
| `columns` | `colonnes` | no |
| `info`, `note` | `info`, `note` | no |
| `tip` | `astuce` | no |
| `warning` | `attention` | no |
| `danger` | `danger` | no |

An unknown name is ignored, and so is the name of a block given to words: the text shows
without it. `markextend.NAMES` maps every word to its English name, and
`markextend.IMAGE_NAMES` does so for the settings of an image.

`{color=red}` or `{color="#c62828"}` gives a colour once, on words or on a block: a CSS
colour name, or a code of three or six hexadecimal digits. On words, a code goes in
quotes. It comes out as `data-couleur`, which
[a script applies](#formulas-in-the-page).

### Tables of a same width

A table is as wide as its content. Under `::: samewidth`, each takes the whole width. A
column whose cells, heading included, have 12 characters or fewer stays narrow; columns
of a same heading are measured together over the block, so that they look alike. The
longest column of a table always takes what is left.

### Formulas

`$…$` in a line, `$$…$$` displayed, wherever it stands, and `$$…$$ (1)` numbered, on
lines of its own. `\$` is a dollar.

### Footnotes

With `Renderer(notes=True)`, `[^1]` calls a note and a line `[^1]: The source.` gives it.
The name is any word without a space. What follows a note without an empty line is part of
it, and so is a paragraph indented by four spaces.

The notes go to the end of the text, numbered in the order of their calls, each with a link
back to every call. What a note holds is read as the text is: links, tags, formulas and the
rules of your site.

| Case | Result |
| --- | --- |
| a call without a note | it stays as typed |
| a note that nothing calls | it does not show |
| two notes of the same name | the first counts |
| a call in a line rendered by `render_inline` | it stays as typed |

`^[a note in the line]` is not read.

### Videos

With `Renderer(videos=True)`, `[[video:address#t=1m30|caption]]`, alone in its paragraph,
shows a video of YouTube or Vimeo [that loads on a click](#videos-in-the-page). The caption
and the start are optional; a start is `90`, `90s`, `1m30` or `1h2m3s`.

| Case | Result |
| --- | --- |
| in a sentence, a heading, a table, or a line rendered by `render_inline` | a link to the video |
| with `video_players=False` | the same |
| an address not recognised, alone in its paragraph | a message that shows the address |
| an address not recognised, elsewhere | the caption, or the address, in italics |
| an ordinary link to a video | a link |

These addresses are recognised, with `http` or `https`:

- `youtube.com/watch?v=…`, `/shorts/…`, `/live/…` and `/embed/…`, also under `www.` and
  `m.`; `youtu.be/…`; `www.youtube-nocookie.com/embed/…`;
- `vimeo.com/…` and `player.vimeo.com/video/…`, with the key of an unlisted video.

The `t` or the `start` of an address copied counts where there is no `#t=`. The rest of the
address is dropped.

### Images

`![caption](name.png#50,centre "Title")`. After the `#`, separated by commas:

| Setting | Effect |
| --- | --- |
| `25`, `50`, `75` | a share of the width, in percent |
| `full`, `pleine` | the whole width |
| `center`, `centre` | centred |
| `left`, `gauche` | on the left, the text beside it |
| `right`, `droite` | on the right, the text beside it |

A title shows under the image. An unknown setting is ignored.

### Tags

`[[pj:name]]` and `[[pj:name|words]]` link to a file. `[[pdf:name#page=3|Title]]`, alone
in its paragraph, shows a PDF where the site has a viewer, and is a link elsewhere. With
either, `#page=3` stays in the address of the link, unless your site gave one that has
an anchor. The words before the colon are the site's choice. In a table, the bar is written `\|`.

## Renderer

```python
Renderer(theme=None, *, math=True, highlight=False, typographer=False, notes=False, videos=False, link=None, link_class="piece-jointe")
```

| Parameter | Meaning |
| --- | --- |
| `theme` | a [`Theme`](#theme-and-css-classes); `Theme()` by default |
| `math` | read the formulas; off, a dollar is a dollar |
| `highlight` | [colour the code](#coloured-code); needs `markextend[code]` |
| `typographer` | `(c)` → ©, `...` → …, `--` → – |
| `notes` | read the [footnotes](#footnotes) |
| `videos` | read the [videos](#videos) |
| `link` | a function that [corrects the address](#addresses-of-links) of each link typed |
| `link_class` | the CSS class of the links that tags give |

A renderer holds no state of a text: build one per site and share it between threads.

```python
renderer.render(text, *, images=None, tags=None, pdf_viewer=None, rules=(), notes_prefix="", language="fr", video_players=True)
renderer.render_inline(text, *, images=None, tags=None, rules=())
```

Both return the HTML as a `str`; `None` counts as an empty text. `render_inline` is for a
line -- a title, a cell -- and puts no paragraph around it.

The last three are for the footnotes and the videos:

- `notes_prefix` starts their identifiers: `article-12` gives `article-12-note-1` and
  `article-12-appel-1`. Give one to each text wherever several share a page or a feed.
  Any string is safe: a sign other than a letter, a digit or `-` becomes its code. Without
  one, it is the prefix of the theme.
- `language`, `"fr"` or `"en"`, is that of the labels a screen reader says: the name of the
  section, "Note 1", "Back to the text", none of which shows; and that of the words around a
  video, which do. They are the only words that `render` adds to a text.
- `video_players`: with `False`, a video is a link wherever it stands. That is for a feed or
  an e-mail, where nothing would play it.

## Images, tags and PDFs

What a writer cites, your site resolves. A *resolver* is a mapping, or a function that
takes the name and returns an address, or `None` for a name it does not know. That is
also how a site hides a file from a reader who may not see it: an unknown name is
written in italics.

- `images` resolves the names of images. Without it, or for an unknown name, the caption
  takes the place of the image.
- `tags` maps the word before the colon to its resolver: `{"pj": files, "pdf": files}`.
  A word that is not in it is not a tag, and the text stays as typed.
- `pdf_viewer` receives a `PdfRequest` -- `address`, `name`, `title` (empty if none
  is given) and `page` (1 by default) -- and returns the HTML of the viewer. Leave it out
  where a viewer has no place, such as a feed or an e-mail.

```python
from html import escape

from markextend import PdfRequest, Renderer


def viewer(pdf: PdfRequest) -> str:
    title = escape(pdf.title or pdf.name)
    return f'<object data="{escape(pdf.address)}#page={pdf.page}" type="application/pdf">{title}</object>\n'


files = {"notes.pdf": "/media/3"}
print(Renderer().render("[[pdf:notes.pdf#page=2|Lecture]]", tags={"pdf": files}, pdf_viewer=viewer))
```

```html
<object data="/media/3#page=2" type="application/pdf">Lecture</object>
```

## Theme and CSS classes

`Theme(prefix="mx-", bootstrap=False)`. The prefix is made of letters, digits, `-` and
`_`, and starts with a letter; anything else raises `ValueError`.

| Name | Without Bootstrap | With Bootstrap 5 |
| --- | --- | --- |
| `left`, `center`, `right` | `mx-gauche`, `mx-centre`, `mx-droite` | `text-start`, `text-center`, `text-end` |
| `justify` | `mx-justifie` | `mx-justifie` |
| `gray` | `mx-gris` | `text-body-secondary` |
| `red`, `green`, `blue` | `mx-rouge`, `mx-vert`, `mx-bleu` | `text-danger`, `text-success`, `text-primary` |
| `small` | `mx-petit` | `small` |
| `large` | `mx-grand` | `mx-grand` |
| `underline` | `mx-souligne` | `text-decoration-underline` |
| `mark` | `mx-surligne` | `mark` |
| `box` | `mx-cadre` | `mx-cadre` |
| `newpage` | `mx-saut-de-page` | `mx-saut-de-page` |
| `samewidth` | `mx-meme-largeur` | `mx-meme-largeur` |
| `columns` | `mx-colonnes` | `mx-colonnes` |
| `info` | `mx-encadre mx-info` | `alert alert-info` |
| `tip` | `mx-encadre mx-astuce` | `alert alert-success` |
| `warning` | `mx-encadre mx-attention` | `alert alert-warning` |
| `danger` | `mx-encadre mx-danger` | `alert alert-danger` |
| an image | `mx-img` | `img-fluid` |
| its width | `mx-img-25`, `-50`, `-75`, `-100` | `w-25`, `w-50`, `w-75`, `w-100` |
| its place | `mx-img-centre`, `-gauche`, `-droite` | `d-block mx-auto`, `float-start me-3 mb-2`, `float-end ms-3 mb-2` |
| around a table | `table-scroll` | `table-responsive` |
| a table | none | `table table-sm table-bordered w-auto mx-tableau` |

In both cases: `mx-figure` and `mx-legende` around a titled image, `mx-equation` and
`mx-etiquette` for a numbered formula, `mx-colonne-courte` for a short column under
`samewidth`; `mx-appel`, `mx-notes` and `mx-retour` for the call, the section and the link
back of the footnotes; `mx-video`, `mx-video-cadre` and `mx-video-bouton` for a video, its frame
and its button, which is `btn btn-primary` with Bootstrap. These have no prefix: `math` and `affichee` (displayed) on the formulas,
`schema` on an SVG image, `code` on coloured code, and `piece-jointe` on the links of
tags, which `link_class` changes.

## The style sheet

`stylesheet(theme, scope=None)` returns the CSS, and the command writes it:

```bash
markextend css --prefix doc- --scope .article > static/doc.css
```

Every rule applies inside the scope, `.doc` by default for the prefix `doc-`: put a
rendered text in `<div class="doc">`. One sheet serves both kinds of theme.

Its colours are custom properties, which start from Bootstrap's where the page has them.
To change one, set it again in a sheet of your own:

```css
.doc { --doc-red: #b3261e; --doc-border: #d0d0d0; }
```

They are `border`, `ground`, `quiet`, `radius`, `red`, `green`, `blue`, `orange` and
`highlight`.

## Formulas in the page

A formula comes out as `<span class="math">` or, displayed, `<span class="math affichee">`,
with its LaTeX escaped. Both can sit in a wrapper that has the class `math` too: only the
innermost is a formula.

`script()` returns the script that typesets them with [KaTeX](https://katex.org) and
applies the colours given by their code; the command writes it:

```bash
markextend js > static/markextend.js
```

```html
<link rel="stylesheet" href="/static/katex/katex.min.css">
<script src="/static/katex/katex.min.js"></script>
<script src="/static/markextend.js"
        data-macros='{"\\vv": "\\overrightarrow{#1}"}'
        data-events="htmx:afterSwap"></script>
```

KaTeX comes from your site, with its extensions -- `mhchem` for chemistry -- between the
two. Both settings are optional:

| Setting | Meaning |
| --- | --- |
| `data-macros` | KaTeX macros, as a JSON object |
| `data-events` | events, separated by spaces, that announce a new text: the formulas and the videos inside their target are made ready |

An event must bubble up to the document, such as
`zone.dispatchEvent(new CustomEvent("text:shown", { bubbles: true }))` after a preview.
The tag cannot be a `type="module"`, which does not know its own settings. Without KaTeX,
the formulas stay as LaTeX and the colours still apply.

The script works under `script-src 'self'; style-src 'self'`: it sets KaTeX's styles
through the CSSOM. The browser still reports, in its console, the attributes it refused
before that. A formula that KaTeX refuses shows as KaTeX writes it, in red.

## Videos in the page

A [video](#videos) comes out as a frame that names its player, without loading it:

```html
<figure class="mx-video" data-lecteur="https://www.youtube-nocookie.com/embed/abcdefghijk?autoplay=1" data-titre="The demonstration (YouTube)">
<div class="mx-video-cadre" hidden><button type="button" class="mx-video-bouton">Play the video on YouTube</button></div>
<figcaption>The demonstration — <a href="https://www.youtube.com/watch?v=abcdefghijk">Watch on YouTube</a></figcaption>
</figure>
```

The script of the [formulas](#formulas-in-the-page) shows the frame, and puts the player in
it on a click, from the mouse or the keyboard; the focus then goes to the player. KaTeX is
not needed for that. The frame has the size of the player, so that nothing moves. Without
the script, the frame stays hidden and the link remains. After a preview, `data-events`
shows the frames of the new text as it typesets its formulas.

The page asks nothing of the two sites before the click. A site with a
`Content-Security-Policy` has to let their players in, and nothing else:

```text
frame-src https://www.youtube-nocookie.com https://player.vimeo.com
```

- The script loads a player from these two origins only, whatever `data-lecteur` says.
- YouTube refuses to play, with its error 153, for a page that does not say where it is. The
  player therefore has its own `referrerPolicy`, `strict-origin-when-cross-origin`: it
  receives the origin of the page, never its path, and the `Referrer-Policy` of your site is
  left alone.
- YouTube is loaded from its domain without cookies, and Vimeo with `dnt=1`, which asks it
  not to track. After the click, both see the address of the reader all the same.

## Coloured code

With `highlight=True`, a fenced block whose language Pygments knows is written
`<pre class="code"><code>…`, with Pygments' classes. Their colours come from Pygments:

```bash
pygmentize -S default -f html -a .code > static/code.css
```

Without Pygments installed, `highlight=True` raises `ImportError`.

## The help for writers

`renderer.guide(language="fr", …)` renders the help, in `"fr"` or `"en"`, as this
renderer shows any text. It leaves out what the site does not offer: formulas,
footnotes, videos and coloured code follow the settings of the renderer, the rest these parameters.

| Parameter | Default | Meaning |
| --- | --- | --- |
| `short` | `False` | a list to keep at hand, without headings, instead of the page |
| `cheatsheet` | `False` | a few lines of examples, for who knows Markdown, instead of the page |
| `images` | `True` | the field takes images |
| `tags` | `("pj", "pdf")` | the tags it takes; the help knows these two |
| `headings` | `True` | tell how to write a heading |
| `extra` | `()` | lines of your own, in Markdown |
| `more` | `True` | the link that ends the cheat sheet: to the whole help, to an address of yours, or none with `False` |
| `level` | `1` | the level of the title of the page, from 1 to 5; its sections are one below |

The lines of `extra` are Markdown like any text, one item each. They end the list of the
short help or of the cheat sheet, and make the last section of the page, "On this site".
That is the place for what only your site knows: `$\ce{H2O}$` if it loads `mhchem`, its own tags, where its
images are chosen.

The whole help is a page of this repository,
[in English](https://github.com/antnardo/markextend/blob/main/docs/WRITING_EN.md) or
[in French](https://github.com/antnardo/markextend/blob/main/docs/WRITING_FR.md), at the
version your site has installed. It explains the whole syntax, with a picture of what
each example gives, and the link says that your site may offer only a part of it. In
`renderer.guide`, it opens in a new tab: a text is being written beside it.

`level` fits the page into yours: `level=3` under an `h2`. The short help and the
cheat sheet have no title.

`guide_source(language, offered, …)` returns the Markdown instead, with the same `short`,
`cheatsheet`, `headings`, `more`, `extra` and `level`; `offered` is what to keep among `"math"`, `"code"`, `"notes"`,
`"images"`, `"pj"`, `"pdf"` and `"videos"`, everything by default. The command writes it, to start a
help of your own from it:

```bash
markextend guide en
markextend guide en --short
markextend guide en --cheatsheet
```

## Addresses of links

Two functions for `Renderer(link=…)`, or for your templates:

- `from_root` has an address without a scheme start from the root of the site --
  `docs/12` and `../docs/12` become `/docs/12` -- since a browser would resolve it under
  the page that happens to show the text. `/…`, `#…`, `?…` and full addresses are left
  alone.
- `external_address` gives `https://` to a site written without it, `www.example.org` or
  `example.org/page`; `from_root` does it too.

The function is called with the addresses writers type, once markdown-it has accepted
them; not with those your resolvers return.

## Rules of the site

`rules` takes [markdown-it core rules](https://markdown-it-py.readthedocs.io), functions
that receive the state and change its tokens. They run after the tags have become links
and before the tables are measured, so a rule can remove links and the tables stay
right. A `:::` block is `container_classes_open` and `container_classes_close`. The
footnotes are already at the end, between `footnote_block_open` and `footnote_block_close`;
their links back come later, out of reach of your rules.

```python
from markextend import Renderer


def open_elsewhere(state):
    for token in state.tokens:
        for child in token.children or ():
            if child.type == "link_open" and child.attrs["href"].startswith("https:"):
                child.attrSet("rel", "noopener")


print(Renderer().render("[a](https://example.org)", rules=[open_elsewhere]))
```

```html
<p><a href="https://example.org" rel="noopener">a</a></p>
```

## Security

The HTML is safe by construction, not by cleaning:

- raw HTML is text;
- `javascript:`, `vbscript:`, `file:` and most `data:` links are not links;
- of what a writer puts in braces, only known names and a checked colour are kept, and
  the attributes are written afresh;
- there is no `style` attribute, so `style-src 'self'` is enough for the HTML itself;
- an image is loaded only if your resolver gives its address;
- the address of a video is built again from its identifier, once checked, and never copied
  from the text; nothing is loaded from its site before a click;
- the identifiers of the footnotes come from `notes_prefix`, made safe, and a number, never
  from the name that the writer gives.

The tests read the HTML of hostile texts back and check that nothing comes out but a
short list of tags and attributes. Two things are trusted, since they come from your
site: the addresses your resolvers return, which are escaped but not checked, and the
HTML of your viewer.

markextend sets no limit on the length of a text; a site that takes texts from anyone
should.

## The same text in a PDF

[reportlab_layout](https://github.com/antnardo/reportlab_layout) sets the same dialect in
a PDF: it cuts a text into the same blocks and formulas, and knows the first fourteen
classes, in English and in lower case. Give it the other names from `NAMES`:

```python
from markextend import NAMES
from reportlab_layout import MARKDOWN_CLASSES, MarkdownStyles

styles = MarkdownStyles(
    classes={word: MARKDOWN_CLASSES[name] for word, name in NAMES.items() if name in MARKDOWN_CLASSES}
)
```

It does not know `samewidth`, `columns` and the boxes, whose text it sets without them,
nor the settings and titles of images, nor tags, nor footnotes, nor videos.
