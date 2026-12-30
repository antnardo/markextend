- <!-- if: headings -->`## Title`, <!-- end -->`**bold**`, `*italic*`, `~~struck~~`, `` `code` ``, `> quotation`, lists `- ` and `1. `, tables `| a | b |`<!-- if: code -->, coloured code ```` ```python ````<!-- end -->
- **Links**: `[words](https://…)`, `[words](/page/)`<!-- if: pj -->; file: `[[pj:name.zip|words]]`<!-- end --><!-- if: pdf -->; PDF in the page: `[[pdf:name.pdf#page=3|Title]]`<!-- end -->
<!-- if: images -->
- **Images**: `![words](name.png)`; settings after `#`: `![words](name.png#50,center)` (25, 50, 75, full; center, left, right); caption: `![words](name.png "Caption")`
<!-- end -->
<!-- if: math -->
- **Formulas**: `$x^2$`, centred `$$…$$`, numbered `$$…$$ (1)`
<!-- end -->
<!-- if: videos -->
- **Videos** (YouTube, Vimeo): `[[video:address#t=1m30|caption]]`
<!-- end -->
<!-- if: notes -->
- **Footnotes**: `a fact[^1]`, then apart `[^1]: The note.`
<!-- end -->
- **Words**: `[words]{.red}`, `[words]{.small .gray}` (gray, red, green, blue, small, large, underline, mark)
- **Blocks**, closed by `:::`: `::: center` (left, right, justify), `::: {.small .gray}`, `::: box`, `::: info`, `::: tip`, `::: warning`, `::: danger`, `::: columns`, `::: samewidth` (tables), `::: newpage` (in print)
