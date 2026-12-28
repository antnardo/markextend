# Changelog

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[Semantic Versioning](https://semver.org/).

## [0.1.0] — unreleased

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
