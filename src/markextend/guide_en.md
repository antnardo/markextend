# Writing guide

Texts are written in Markdown. An HTML tag shows as it is typed: it does nothing.

## Paragraphs and emphasis

A line break alone does not count; an empty line separates two paragraphs.

| You write | You get |
| --- | --- |
| `**bold**` | **bold** |
| `*italic*` | *italic* |
| `~~struck~~` | ~~struck~~ |
| `` `code` `` | `code` |
| `[words](https://example.org)` | [words](https://example.org) |

A page of this site is given from the root: `[words](/folder/page/)`.

<!-- if: headings -->
At the start of a line, `## Title` makes a heading, and `### Title` a smaller one.

<!-- end -->
At the start of a line, `> text` makes a quotation, and `---` alone on its line a rule.

## Lists

An empty line before the list, then one item per line. Two more spaces before the dash
make a sub-item; three, under a numbered item.

```text
- first item
- second item
  - a sub-item

1. first question
2. second question
```

## Coloured, small, highlighted words

The words in square brackets, then one or more names in braces, each after a dot.

| You write | You get |
| --- | --- |
| `[wrong]{.red}` | [wrong]{.red} |
| `[right]{.green}` | [right]{.green} |
| `[to check]{.blue}` | [to check]{.blue} |
| `[note]{.small .gray}` | [note]{.small .gray} |
| `[title]{.large}` | [title]{.large} |
| `[important]{.underline}` | [important]{.underline} |
| `[remember]{.mark}` | [remember]{.mark} |

Another colour: `[word]{color="#c62828"}`.

## Blocks

A line `:::` followed by a name, the text, then a line `:::` alone. Several names go in
braces.

```text
::: {.center .box}
The result to remember.
:::
```

::: {.center .box}
The result to remember.
:::

- `left`, `center`, `right`, `justify`: the alignment; `center` centres a table too;
- `box`: a frame around the block;
- `columns`: the text in two columns;
- `newpage`: a new page in print;
- `gray`, `red`, `green`, `blue`, `small`, `large`, `underline`, `mark`: as for words.

A block can hold another one: the outer one takes one more colon, `::::`, where it
opens and where it closes.

## Boxes

::: info
`::: info`: a detail.
:::

::: tip
`::: tip`: a piece of advice.
:::

::: warning
`::: warning`: a trap.
:::

::: danger
`::: danger`: a risk.
:::

## Tables

A heading line, a line of dashes, then a line per row. `:---:` centres a column,
`---:` aligns it on the right.

```text
| Quantity | Value |
| --- | ---: |
| Mass | 12 |
| Duration | 3.5 |
```

| Quantity | Value |
| --- | ---: |
| Mass | 12 |
| Duration | 3.5 |

Between `::: samewidth` and `:::`, all the tables take the same width, and their short
columns stay narrow.

<!-- if: math -->
## Formulas

Formulas are written in LaTeX: `$x^2$` in a sentence, `$$…$$` for a centred one,
`$$…$$ (1)` to number it.

```text
The energy $E$ satisfies

$$E = \frac{1}{2} m v^2$$ (1)
```

The energy $E$ satisfies

$$E = \frac{1}{2} m v^2$$ (1)

| You write | You get |
| --- | --- |
| `$\frac{a}{b}$` | $\frac{a}{b}$ |
| `$\sqrt{2}$` | $\sqrt{2}$ |
| `$v_0$` | $v_0$ |
| `$e^{-t/\tau}$` | $e^{-t/\tau}$ |
| `$\vec{E}$` | $\vec{E}$ |

A dollar that does not open a formula is written `\$`.

<!-- end -->
<!-- if: images -->
## Images

`![caption](name.png)`, where `name.png` is the name of an image attached to the text.
An image from another site does not show. After a `#`, its width and its place:

```text
![The setup](setup.png#50,center)
```

- `25`, `50`, `75`: a share of the width; `full`: the whole width;
- `center`; `left` or `right`, with the text beside it.

A title in quotes shows under the image:
`![The setup](setup.png#50,center "Figure 1: the setup")`.

<!-- end -->
<!-- if: pj -->
## Files to download

`[[pj:name.zip]]` gives a link to the attached file `name.zip`;
`[[pj:name.zip|the program]]` chooses the words of the link. In a table, the bar is
written `\|`.

<!-- end -->
<!-- if: pdf -->
## PDFs in the page

Alone in its paragraph, `[[pdf:name.pdf]]` shows the document;
`[[pdf:name.pdf#page=3|The lecture]]` opens it at page 3, under a title. In a sentence
it is a link.

<!-- end -->
<!-- if: videos -->
## Videos

Alone in its paragraph, `[[video:address|caption]]` shows a video of YouTube or Vimeo,
where `address` is that of its page. It loads only on a click. After the address,
`#t=1m30` starts it from there. In a sentence it is a link.

```text
[[video:https://www.youtube.com/watch?v=abcdefghijk#t=1m30|The demonstration]]
```

<!-- end -->
<!-- if: notes -->
## Footnotes

`[^1]` in the sentence calls a note, and a line `[^1]:` gives it, anywhere in the text.

```text
The Earth is 150 million kilometres from the Sun[^1].

[^1]: On average, since its orbit is not a circle.
```

The notes show at the end, numbered in the order of the calls. In place of `1`, a name
without spaces does as well: `[^orbit]`.

<!-- end -->
<!-- if: code -->
## Coloured code

Three backticks and the language, the code, then three backticks.

````text
```python
print("hello")
```
````

```python
print("hello")
```

<!-- end -->
