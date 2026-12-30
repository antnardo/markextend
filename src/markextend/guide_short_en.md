- **Paragraphs**: an empty line separates them; a line break alone does not count.
- **Emphasis**: `**bold**`, `*italic*`, `~~struck~~`, `` `code` ``; at the start of a line, `> text` for a quotation.
<!-- if: headings -->
- **Headings**: `## Title`, then `### Title` for a smaller one.
<!-- end -->
- **Links**: `[words](https://example.org)`; a page of this site, from the root: `[words](/folder/page/)`.
- **Lists**: an empty line before, then one item per line; numbered, with `1.`, `2.`…
  ```text
  - first item
  - second item
    - a sub-item
  ```
- **Tables**: a heading line, a line of dashes (`:---:` centres the column), then a line per row.
  ```text
  | Quantity | Value |
  | --- | :---: |
  | Mass | 12 |
  ```
- **A few words**: `[these words]{.red}`, or several names, `[these words]{.small .gray}`. The names: `gray`, `red`, `green`, `blue`, `small`, `large`, `underline`, `mark`.
- **A whole passage**: `::: center` on a line, the text, then `:::` alone on a line. Besides the names above: `left`, `center` (a table too), `right`, `justify`, `box`, `columns`, `newpage` (in print), `samewidth` (for tables).
  ```text
  ::: {.center .box}
  The result to remember.
  :::
  ```
- **Boxes**: the same, with `::: info`, `::: tip`, `::: warning` or `::: danger`.
<!-- if: math -->
- **Formulas**, in LaTeX: `$x^2$` in a sentence, `$$…$$` for a centred one, `$$…$$ (1)` to number it. For example `$\frac{a}{b}$`, `$\sqrt{2}$`, `$v_0$`, `$e^{-t/\tau}$`, `$\vec{E}$`.
<!-- end -->
<!-- if: images -->
- **Images** attached to the text: `![caption](name.png)`, or `![caption](name.png#50,center)` with a width (`25`, `50`, `75`, `full`) and a place (`center`, `left`, `right`). A title under the image: `![caption](name.png "Figure 1")`.
<!-- end -->
<!-- if: pj -->
- **Files** to download: `[[pj:name.zip]]`, or `[[pj:name.zip|words of the link]]`.
<!-- end -->
<!-- if: pdf -->
- **PDFs** shown in the page: `[[pdf:name.pdf]]`, alone in its paragraph; at page 3 and under a title: `[[pdf:name.pdf#page=3|Title]]`.
<!-- end -->
<!-- if: videos -->
- **Videos** of YouTube or Vimeo: `[[video:address|caption]]`, alone in its paragraph; `#t=1m30` after the address starts it from there.
<!-- end -->
<!-- if: notes -->
- **Footnotes**: `[^1]` in the sentence, then `[^1]: The note.` on a line of its own.
<!-- end -->
<!-- if: code -->
- **Coloured code**: ```` ```python ```` on a line, the code, then ```` ``` ```` alone on a line.
<!-- end -->
- **HTML**: a tag shows as it is typed, it does nothing.
