"""``reportlab_layout.markdown`` cuts a text into the same blocks, classes and formulas.

It sets in a PDF what this package shows on a page. Names in French, and those it does not
define, are given to it from ``NAMES``; what it still lacks is written down at the end.
"""

import pytest
from markdown_it.tree import SyntaxTreeNode
from reportlab_layout import MARKDOWN_CLASSES, MarkdownStyles, markdown_flowables
from reportlab_layout.markdown import math_fragments, parse_markdown

from corpus import TEXTS
from markextend import NAMES, Renderer
from markextend.attributes import block_names

SHARED = {word: MARKDOWN_CLASSES[name] for word, name in NAMES.items() if name in MARKDOWN_CLASSES}


def tree(text):
    renderer = Renderer()
    return SyntaxTreeNode(renderer._parser.parse(text, renderer._env(None, None, None, ())))


def problems(text):
    found = []
    markdown_flowables(text, styles=MarkdownStyles(classes=SHARED), problems=found)
    return [problem.message for problem in found if problem.kind == "class"]


@pytest.mark.parametrize("text", TEXTS.values(), ids=TEXTS)
def test_the_same_blocks_in_the_same_order(text):
    ours, theirs = list(tree(text).walk()), list(parse_markdown(text).walk())
    assert [n.type for n in ours] == [n.type for n in theirs]
    assert [n.content for n in ours[1:] if not n.children] == [
        n.content for n in theirs[1:] if not n.children
    ]


@pytest.mark.parametrize("text", TEXTS.values(), ids=TEXTS)
def test_the_same_formulas(text):
    assert math_fragments(tree(text)) == math_fragments(parse_markdown(text))


@pytest.mark.parametrize("text", TEXTS.values(), ids=TEXTS)
def test_every_class_is_known_to_both(text):
    assert problems(text) == []


def test_the_classes_of_the_pdf_are_all_here():
    assert set(MARKDOWN_CLASSES) <= set(NAMES)


@pytest.mark.parametrize("word", SHARED)
def test_a_shared_word_opens_the_same_block(word):
    assert problems(f"::: {{.{word}}}\nText.\n:::") == []
    assert MARKDOWN_CLASSES[block_names(word)[0]] is SHARED[word]


@pytest.mark.parametrize("text", ["::: unknown\nText.\n:::", "[w]{.unknown}", "[w]{.center}", "[w]{title=x}"])
def test_what_one_ignores_the_other_does_too(text):
    assert problems(text)
    assert "class=" not in Renderer().render(text)


def test_what_the_pdf_does_not_define():
    assert set(NAMES.values()) - set(MARKDOWN_CLASSES) == {
        "samewidth", "columns", "info", "tip", "warning", "danger",
    }  # fmt: skip
