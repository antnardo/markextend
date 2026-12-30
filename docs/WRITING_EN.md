# Writing help

[Français](WRITING_FR.md)

A text is written in Markdown: a few signs, around words or at the start of a line, give
it its shape. This page explains the whole syntax, with the result under each example.

- **A site may offer only a part of it**: no images, no formulas or no files, for instance.
  Its own help says what it takes.
- **Colours and fonts change from one site to another.** The pictures on this page show the
  default look.
- **HTML does nothing**: a tag such as `<b>` shows as it is typed.

## Contents

- [The essentials](#the-essentials)
- [Paragraphs and line breaks](#paragraphs-and-line-breaks)
- [Bold, italics, strikethrough](#bold-italics-strikethrough)
- [Headings](#headings)
- [Quotations and rules](#quotations-and-rules)
- [Links](#links)
- [Lists](#lists)
- [Tables](#tables)
- [Coloured, small, highlighted words](#coloured-small-highlighted-words)
- [Blocks](#blocks)
- [Callouts](#callouts)
- [Formulas](#formulas)
- [Images](#images)
- [Files to download](#files-to-download)
- [A PDF in the page](#a-pdf-in-the-page)
- [Videos](#videos)
- [Footnotes](#footnotes)
- [Code](#code)
- [Typing a sign as it is](#typing-a-sign-as-it-is)
- [A complete example](#a-complete-example)
- [When the result is a surprise](#when-the-result-is-a-surprise)
- [All the names](#all-the-names)

## The essentials

| To get | Type |
| --- | --- |
| bold, italics | `**bold**`, `*italics*` |
| a heading | `## Heading` |
| a link | `[words](https://example.org)` |
| a list | `- first`, then `- second` on the next line |
| words in red | `[these words]{.red}` |
| a centred passage | `::: center`, the passage, then `:::`, each on its own line |
| a formula | `$x^2$` |
| an image | `![description](name.png)` |
| an attached file | `[[pj:name.zip\|words of the link]]` |
| a video | `[[video:address\|caption]]`, alone in its paragraph |
| a footnote | `a fact[^1]`, then `[^1]: The note.` on a line of its own |

## Paragraphs and line breaks

An **empty line** separates two paragraphs. A line break alone does not count: the text
goes on along the same line. To start a new line within a paragraph, end the line with
`\`, or with two spaces.

```markdown
This sentence is typed
on two lines, but shows as one.

An empty line starts a paragraph.

12 Lilac Street\
London
```

<img src="images/paragraphs-en.png" alt="Three paragraphs, the last one on two lines" width="680">

## Bold, italics, strikethrough

```markdown
A word in **bold**, in *italics*, in ***bold italics***, ~~struck through~~,
or written as `code`.
```

<img src="images/emphasis-en.png" alt="The words with their emphasis" width="680">

The signs touch the words: `** bold **`, with spaces inside, stays as typed.

## Headings

One or more `#` at the start of a line, then **a space**, then the heading. The more `#`,
the smaller the heading, down to six. A single `#` is usually kept for the title of the
page: start with two.

```markdown
## The set-up

### The equipment

A mass and a spring.
```

<img src="images/headings-en.png" alt="A heading, a smaller heading and a sentence" width="680">

## Quotations and rules

`>` at the start of a line makes a quotation. `---`, alone between two empty lines, draws a
rule.

```markdown
> A quotation may take
> several lines.
>
> And several paragraphs.

---

The rest of the text.
```

<img src="images/quotation-en.png" alt="A quotation of two paragraphs, a rule and a sentence" width="680">

Without the empty line above it, `---` turns the line before it into a heading.

## Links

The words to click in square brackets, then the address in round ones, with **no space**
between the two.

```markdown
See [the official site](https://example.org), [a page of this site](/folder/page/),
or write to [the office](mailto:office@example.org).

The address alone, in angle brackets: <https://example.org>.
```

<img src="images/links-en.png" alt="Links in a sentence" width="680">

- A page of the same site is cited from the root, with a `/` at the start:
  `[words](/folder/page/)`.
- An address typed alone, without angle brackets, cannot be clicked.
- An address that contains spaces goes in angle brackets:
  `[words](</my folder/page/>)`.

## Lists

One item per line, after `-` and a space, or `1.` and a space. A sub-item is indented to
the text of its item: **two spaces** under a dash, **three** under a number.

```markdown
- first item
- second item
  - a sub-item
  - another one

1. first question
2. second question
   - a detail
3. third question
```

<img src="images/lists-en.png" alt="A bulleted list and a numbered list, with sub-items" width="680">

The numbers start from the first one typed and go up one by one. A list that starts from
another number than 1 needs an empty line before it.

An item may hold several paragraphs, a formula or a table, as long as they are indented in
the same way:

```markdown
4. Measure the mass.

   Wait until the display is steady.

5. Write the result down.
```

<img src="images/long-list-en.png" alt="A list that starts from 4, with an item of two paragraphs" width="680">

## Tables

A heading line, a line of dashes, then one line per row. Bars `|` separate the columns; they
need not be aligned. Colons in the line of dashes set the alignment:

| Dashes | Column |
| --- | --- |
| `---` | on the left |
| `:---:` | centred |
| `---:` | on the right |

```markdown
| Quantity | Symbol | Value |
| --- | :---: | ---: |
| Mass | $m$ | 12.5 |
| Duration | $\tau$ | **3.25** |
```

<img src="images/table-en.png" alt="A table of three columns, aligned left, centre and right" width="680">

- A cell takes bold, a colour, a link or a formula, but no list and no line break.
- A bar inside a cell is written `\|`, even in a formula or a tag: `[[pj:name.zip\|words]]`.
- A cell too many for the heading line disappears.
- To centre the table itself, put it between `::: center` and `:::`.

### Tables of the same width

A table is as wide as its content. Between `::: samewidth` and `:::`, all of them take the
whole width, and their short columns stay narrow.

```markdown
::: samewidth
| Day | Work to do |
| --- | --- |
| Monday | Read the first chapter |

| Day | Work to do |
| --- | --- |
| Wednesday | Go over the exercises of the first chapter and prepare the second |
:::
```

<img src="images/samewidth-en.png" alt="Two tables of the same width, whose first column stays narrow" width="680">

## Coloured, small, highlighted words

The words in square brackets, then a name in braces, **after a dot**, with no space between
`]` and `{`. Several names follow one another, separated by a space.

```markdown
[gray]{.gray}, [red]{.red}, [green]{.green}, [blue]{.blue},
[small]{.small}, [large]{.large}, [underlined]{.underline}, [highlighted]{.mark}

Several at once: [a quiet remark]{.small .gray},
[**due on Monday**]{.red .underline}.

Another colour: [purple]{color="#7b1fa2"} or [orange]{color=orange}.
```

<img src="images/words-en.png" alt="Words in colour, small, large, underlined and highlighted" width="680">

With `color`, the colour is an English name (`orange`, `purple`, `teal`…) or a code of three
or six hexadecimal digits, such as `#7b1fa2`. The code goes in quotes.

## Blocks

To act on a whole passage: a line `:::` followed by a name, the passage, then a line `:::`
alone. The passage may hold paragraphs, lists, tables or formulas.

```markdown
::: center
This paragraph is centred.
:::

::: right
This one is on the right.
:::

::: box
And this one in a box.
:::
```

<img src="images/blocks-en.png" alt="A centred paragraph, one on the right and one in a box" width="680">

| Name | Effect |
| --- | --- |
| `left`, `center`, `right`, `justify` | the alignment; `center` centres a table too |
| `box` | a box around the passage |
| `columns` | the passage in two columns, if the screen is wide enough |
| `gray`, `red`, `green`, `blue` | the colour |
| `small`, `large`, `underline`, `mark` | as on words |
| `samewidth` | [tables of the same width](#tables-of-the-same-width) |
| `newpage` | a new page when printed; nothing on the screen |
| `info`, `tip`, `warning`, `danger` | [a callout](#callouts) |

### Several names

They go in braces, each after a dot. A colour of your own joins them with `color`.

```markdown
::: {.center .box .large}
The result to remember.
:::

::: {.small color="#7b1fa2"}
A small note, in purple.
:::
```

<img src="images/block-names-en.png" alt="A large sentence, centred in a box, then a purple note" width="680">

### A block inside another

The outer one takes **one more colon**, where it opens and where it closes. With three
everywhere, the first `:::` would close the wrong one.

```markdown
:::: box
Before you start:

::: warning
Unplug the device.
:::

Then open the case.
::::
```

<img src="images/nested-blocks-en.png" alt="A warning inside a box" width="680">

### Two columns

```markdown
::: columns
**For**

- fast
- cheap

**Against**

- less accurate
- noisy
:::
```

<img src="images/columns-en.png" alt="Two lists side by side" width="680">

The text fills the first column, then the second: where it breaks depends on the length of
each part.

### A new page when printed

```text
::: newpage
:::
```

What follows starts a page on paper, or in a PDF printed from the browser.

## Callouts

Four blocks that catch the eye, from the calmest to the most serious.

```markdown
::: info
Something useful to know.
:::

::: tip
Advice that saves time.
:::

::: warning
A trap to avoid.
:::

::: danger
A real risk.
:::
```

<img src="images/callouts-en.png" alt="Four callouts of different colours" width="680">

A callout has no title of its own: a first line in bold serves as one.

## Formulas

Formulas are written in LaTeX: between two `$` in a sentence, between `$$` for a formula
centred on its own line. A number in brackets after the `$$` numbers it; it then stands
alone between two empty lines.

```markdown
The kinetic energy $E_k$ of a mass $m$ is

$$E_k = \frac{1}{2} m v^2$$ (1)

and stays the same if no force does work:

$$\frac{dE_k}{dt} = 0$$
```

<img src="images/formulas-en.png" alt="A numbered formula and a centred formula" width="680">

### The usual ones

```markdown
| Type | To get |
| --- | --- |
| `x^2`, `x^{10}` | $x^2$, $x^{10}$ |
| `v_0`, `v_{max}` | $v_0$, $v_{max}$ |
| `\frac{a}{b}` | $\frac{a}{b}$ |
| `\sqrt{2}`, `\sqrt[3]{x}` | $\sqrt{2}$, $\sqrt[3]{x}$ |
| `\alpha, \Delta, \omega` | $\alpha, \Delta, \omega$ |
| `\vec{E}`, `\overrightarrow{AB}` | $\vec{E}$, $\overrightarrow{AB}$ |
| `\sin x`, `\ln x`, `e^{-t/\tau}` | $\sin x$, $\ln x$, $e^{-t/\tau}$ |
| `a \times b`, `a \cdot b` | $a \times b$, $a \cdot b$ |
| `\leq, \geq, \neq, \approx` | $\leq, \geq, \neq, \approx$ |
| `\int_0^1 f(x)\,dx` | $\int_0^1 f(x)\,dx$ |
| `\sum_{k=1}^{n} k` | $\sum_{k=1}^{n} k$ |
| `3.5\ \text{m}` | $3.5\ \text{m}$ |
```

<img src="images/common-formulas-en.png" alt="A table of LaTeX and what it gives" width="680">

Braces group what goes together: `x^10` raises only the 1, `x^{10}` the whole number. Words
go in `\text{…}`.

### On several lines

`\\` starts a new line, and `&` marks where the lines align.

```markdown
$$
\begin{aligned}
(a + b)^2 &= (a + b)(a + b) \\
          &= a^2 + 2ab + b^2
\end{aligned}
$$

$$
|x| = \begin{cases}
  x & \text{if } x \geq 0 \\
  -x & \text{otherwise}
\end{cases}
\qquad
M = \begin{pmatrix} 1 & 2 \\ 3 & 4 \end{pmatrix}
$$
```

<img src="images/formula-lines-en.png" alt="An aligned calculation, a definition by cases and a matrix" width="680">

### Writing a price

Two dollars in one paragraph open and close a formula. For a real dollar, type `\$`:
`between \$5 and \$6`.

## Images

The image is first **attached to the text**, where the site offers it; it is then cited by
its name. An image from another site does not show.

```markdown
![A mass at the end of a string](pendulum.svg#25,center)
```

<img src="images/image-en.png" alt="A centred drawing, a quarter of the width" width="680">

The words in square brackets **describe the image**: screen readers read them aloud, and
they take its place if it is missing.

After the name, a `#`, then the settings, separated by commas, without spaces:

| Setting | Effect |
| --- | --- |
| `25`, `50`, `75` | a share of the width, in percent |
| `full` | the whole width |
| `center` | in the centre |
| `left`, `right` | on the side, and the text goes beside it |

Without a setting, the image keeps its size, reduced if it is wider than the page. On a
phone, `25` and `50` take the whole width, and nothing goes beside the image.

### Text beside the image

```markdown
![A mass at the end of a string](pendulum.svg#25,right)
The pendulum is released at rest. It swings about the vertical, and its swings slowly fade
because of the friction of the air. To measure its period, count ten swings back and forth
and divide the duration by ten: the error made when starting the stopwatch becomes ten
times smaller.
```

<img src="images/image-right-en.png" alt="A paragraph on the left of a drawing" width="680">

### A caption

In quotes, after the name and its settings. It shows as it is typed: no bold, no formula.

```markdown
![A mass at the end of a string](pendulum.svg#25,center "Figure 1: the pendulum")
```

<img src="images/image-caption-en.png" alt="A centred drawing with its caption below" width="680">

A name that contains spaces goes in angle brackets: `![The set-up](<my set-up.png>)`. It is
better avoided when you name the file.

## Files to download

A file attached to the text is cited in double square brackets, after `pj:`. A bar adds the
words of the link; without it, they are the name of the file.

```markdown
Download [[pj:measures.zip]] or [[pj:measures.zip|the table of measures]].
```

<img src="images/files-en.png" alt="Two links to a file, by its name and by words" width="680">

- The name is **exactly** that of the file, with its extension.
- A name the site does not know shows in italics, without a link.
- `#page=3` after the name of a PDF opens it at that page:
  `[[pj:lecture.pdf#page=3|page 3 of the lecture]]`.
- The words of the link take neither bold nor colour; put those around it:
  `**[[pj:measures.zip|the measures]]**`.

## A PDF in the page

`[[pdf:…]]`, **alone in its paragraph**, shows the document within the text:

```text
[[pdf:lecture.pdf]]

[[pdf:lecture.pdf#page=3|The lecture, from page 3]]
```

- `#page=3` opens it at that page.
- Its title comes after the bar.
- In a sentence, or where the site cannot show a PDF, it is a link.

## Videos

A video of YouTube or Vimeo shows within the text with `[[video:…]]`, **alone in its
paragraph**. The address is that of its page, copied from the browser; the caption comes
after the bar.

```markdown
[[video:https://www.youtube.com/watch?v=abcdefghijk#t=1m30|The demonstration]]
```

<img src="images/video-en.png" alt="An empty frame with a button to play the video, and its caption below" width="680">

- `#t=1m30` starts the video from there; `#t=90` and `#t=1h2m3s` do as well.
- The video loads only **on a click**. Before it, nothing is asked of YouTube or Vimeo.
- In a sentence, the tag gives a link to the video. An ordinary link,
  `[words](https://…)`, stays a link, even alone in its paragraph.
- The videos of other sites do not show: a link leads to them.

## Footnotes

`[^1]` in the sentence calls a note. The note itself is written on a line of its own, which
starts with `[^1]:`, anywhere in the text: right below the paragraph, or at the very end.

```markdown
The Earth is 150 million kilometres from the Sun[^distance], and light takes eight minutes
to cover them[^1].

[^distance]: On **average**: its orbit is not a circle.

[^1]: Divide the distance by $c$. See [how the metre is defined](/metre/).
```

<img src="images/notes-en.png" alt="Two calls, and the two notes at the end of the text" width="680">

- The notes show **at the end of the text**, numbered in the order of the calls, whatever
  their names. A click on the call leads to the note, and the arrow back to the call.
- The name is a number or a word, without spaces. It does not show.
- A note takes bold, a link, a formula, a file. For a second paragraph, an empty line, then
  four spaces at the start of the line.
- The same note may be called several times: it then has as many arrows.
- An empty line separates the note from the paragraph that follows; without it, the
  paragraph is part of the note.

## Code

In a sentence, between backticks: `` `x = 1` ``. On several lines, between two lines of
three backticks. The name of the language after the first ones colours the code.

````markdown
The function `mean`:

```python
def mean(values):
    """The mean of a list of numbers."""
    return sum(values) / len(values)
```
````

<img src="images/code-en.png" alt="A Python function in colour" width="680">

- Some names of languages: `python`, `c`, `java`, `javascript`, `sql`, `html`, `latex`,
  `bash`. An unknown name leaves the code without colours.
- Nothing acts inside code: no star, no dollar, no bracket.
- Code that itself contains a backtick goes between two:
  ``` `` a`b `` ```.
- Four spaces at the start of a line, after an empty line, make a block of code too, often
  without meaning to.

## Typing a sign as it is

A backslash before a sign stops it from acting.

```markdown
2 \* 3 \* 4, a price of \$5, a \[bracket\], a backslash \\.

\# This line is not a heading.

\- This one is not a list.
```

<img src="images/signs-en.png" alt="Signs shown as they are" width="680">

## A complete example

```markdown
## Measuring the period of a pendulum

What is the period $T$ of a pendulum of length $\ell$? For small swings,

$$T = 2\pi \sqrt{\frac{\ell}{g}}$$ (1)

![A mass at the end of a string](pendulum.svg#25,right "The pendulum")
To measure it, hang a mass from a thin string, and note the length between the point where
it hangs and the centre of the mass.

1. Move the mass aside by a **small angle**, then release it.
2. Time ten swings back and forth.
3. Start again with another length.

::: samewidth
| Length (m) | Duration of ten periods, on the stopwatch (s) |
| --- | --- |
| 0.50 | 14.2 |
| 1.00 | 20.1 |
:::

::: warning
Formula (1) holds only for **small** angles.
:::

The details are in [[pj:measures.zip|the table of measures]].
[Due on Friday.]{.red}
```

<img src="images/complete-en.png" alt="A whole page: heading, image, formula, list, table, callout and link" width="680">

## When the result is a surprise

| What you see | Why | What to do |
| --- | --- | --- |
| Two lines join up | a line break alone does not count | an empty line, or `\` at the end of the line |
| `#Heading` stays as typed | a space is missing | `# Heading` |
| A sentence has become a heading | `---` stands right below it | an empty line before `---` |
| A numbered list stays in the paragraph | it does not start from 1 | an empty line before it |
| A sub-item makes another list | it is not indented enough | three spaces under a number |
| A table stays as bars | the line of dashes is missing, or has not as many columns as the heading line | complete it |
| A cell is cut | it contains a bar | `\|` |
| `[word]{.red}` shows without a colour | the name is unknown, or only for blocks | see [the names](#all-the-names) |
| `{color=#c62828}` shows in full | the code is not in quotes | `{color="#c62828"}` |
| All that follows is in the box | the closing `:::` is missing | add it, alone on its line |
| A block stops too early | another block has closed inside it | `::::` for the outer one |
| Part of a sentence has become a formula | it contains two dollars | `\$` |
| A formula shows in red | its LaTeX has an error | check the braces and the names |
| The description replaces the image | the image is not attached, or has another name | check the name, the extension and the capitals |
| `![…](my image.png)` stays as typed | the name contains a space | `![…](<my image.png>)` |
| "Unknown video" | the address is not that of a YouTube or Vimeo video | copy it from the page of the video |
| A video is only a link | the tag is not alone in its paragraph | an empty line before and after |
| `[^1]` stays as typed | no line `[^1]:` gives the note, or it has another name | add it |
| A note does not show | nothing calls it | put `[^1]` in the text |
| A paragraph shows as code | it starts with four spaces | remove them |

## All the names

Each name exists in English and in French, and capitals do not matter.

| English | French | On words | On a block |
| --- | --- | :---: | :---: |
| `gray` | `gris` | yes | yes |
| `red` | `rouge` | yes | yes |
| `green` | `vert` | yes | yes |
| `blue` | `bleu` | yes | yes |
| `small` | `petit` | yes | yes |
| `large` | `grand` | yes | yes |
| `underline` | `souligne`, `souligné` | yes | yes |
| `mark` | `surligne`, `surligné` | yes | yes |
| `left` | `gauche` | | yes |
| `center` | `centre` | | yes |
| `right` | `droite` | | yes |
| `justify` | `justifie`, `justifié` | | yes |
| `box` | `cadre` | | yes |
| `columns` | `colonnes` | | yes |
| `samewidth` | `memelargeur`, `mêmelargeur` | | yes |
| `newpage` | `nouvellepage` | | yes |
| `info`, `note` | `info`, `note` | | yes |
| `tip` | `astuce` | | yes |
| `warning` | `attention` | | yes |
| `danger` | `danger` | | yes |

For images: `full` or `pleine`, `center` or `centre`, `left` or `gauche`, `right` or
`droite`.
