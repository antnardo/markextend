# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/).

## [0.5.0] — 2026-12-30

### Added

- Videos of YouTube and Vimeo, `[[video:address#t=1m30|caption]]`, with
  `Renderer(videos=True)`. They load on a click, and nothing is asked of these sites before.
  They are off by default, and a text without a video gives the same HTML either way.
- `video_players` in `Renderer.render`: with `False`, for a feed, a video is a link.
- The script shows the frames of the videos and plays them. A site that turns them on takes
  the style sheet and the script again (`markextend css`, `markextend js`), and opens its
  policy to the two players, as the documentation says.
- The three helps explain the videos, where the renderer reads them.

### Changed

- `guide_source()` and `markextend guide`, which give every part by default, now include the
  videos; the part is named `"videos"`.

### Fixed

- In `Renderer.guide("en")`, the labels of a footnote written in `extra` were in French.

## [0.4.0] — 2026-12-29

### Added

- Footnotes, `[^1]` and `[^1]: The source.`, with `Renderer(notes=True)`. They are off by
  default, and a text without a note gives the same HTML either way.
- `notes_prefix` and `language` in `Renderer.render`: what the identifiers of the footnotes
  start with, and the language of their labels.
- The three helps explain the footnotes, where the renderer reads them.

### Changed

- `guide_source()` and `markextend guide`, which give every part by default, now include the
  footnotes; the part is named `"notes"`.
- `mdit-py-plugins` 0.4.1 or later.

## [0.3.2] — 2026-12-28

### Changed

- The help on the repository, `docs/WRITING_EN.md` and `docs/WRITING_FR.md`, is now a full
  guide: each piece of syntax explained, with an example and a picture of what it gives,
  and a table of what may go wrong.

### Fixed

- The number of a formula showed beyond an image placed beside it, on the far side.

## [0.3.1] — 2026-12-28

### Fixed

- In the help on the repository, the numbered formula was squeezed into a column.

## [0.3.0] — 2026-12-28

### Added

- A cheat sheet for writers who know Markdown, six lines of examples, in French and in
  English: `cheatsheet=True` in `Renderer.guide` and `guide_source`,
  `markextend guide --cheatsheet`. It ends on a link to the whole help, which `more`
  replaces by a page of the site or removes.
- The whole help as a page of the repository, `docs/WRITING_EN.md` and
  `docs/WRITING_FR.md`.

## [0.2.0] — 2026-12-28

### Added

- A short help for writers, a list to keep at hand, in French and in English:
  `short=True` in `Renderer.guide` and `guide_source`, `markextend guide --short`.
- In both, `headings=False` leaves out how to write a heading, `extra` adds the lines
  of a site, and `level` sets the level of the title of the page.
- The page also shows common formulas, how to link to a page of the site, and how to
  indent an item under a numbered one.
- `IMAGE_NAMES`, the settings of an image, next to `NAMES`.

### Fixed

- A quotation that ended on a table and an empty `>` line raised `IndexError` with
  several versions of markdown-it-py and mdit-py-plugins.
- `[[pj:name#page=3]]`, and `[[pdf:…]]` where it is a link, lost the page.
- A box or a frame ran under a floating image taller than its text.
- With Bootstrap, small and floating images did not take the whole width on a phone.

## [0.1.0] — 2026-12-28

### Added

- `Renderer`: CommonMark with tables and strikethrough, blocks of classes
  (`::: center`), words (`[text]{.red}`), boxes, formulas for KaTeX, sized and
  captioned images, `[[pj:…]]` and `[[pdf:…]]` tags. No raw HTML, no `style`
  attribute, no attribute of the writer's own.
- `Theme`: the prefix of the CSS classes, and Bootstrap 5's classes or not.
- `stylesheet` and `markextend css`: the style sheet for a prefix.
- `script` and `markextend js`: the script that has KaTeX typeset the formulas and
  applies the colours given by their code.
- `Renderer.guide`, `guide_source` and `markextend guide`: a help page for
  writers, in French and in English.
- `from_root` and `external_address`, ready-made corrections of the addresses
  writers type.
- Coloured code with Pygments, as the extra `markextend[code]`.
