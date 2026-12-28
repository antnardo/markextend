import pytest

from markextend.names import BLOCK_ONLY, NAMES


@pytest.mark.parametrize(
    ("french", "english"),
    [
        ("gauche", "left"), ("centre", "center"), ("droite", "right"), ("justifié", "justify"),
        ("gris", "gray"), ("rouge", "red"), ("vert", "green"), ("bleu", "blue"),
        ("petit", "small"), ("grand", "large"), ("souligné", "underline"), ("surligné", "mark"),
        ("cadre", "box"), ("nouvellepage", "newpage"), ("mêmelargeur", "samewidth"),
        ("colonnes", "columns"), ("astuce", "tip"), ("attention", "warning"), ("note", "info"),
    ],
)  # fmt: skip
def test_a_french_word_is_its_english_equal(french, english):
    assert NAMES[french] == NAMES[english] == english


def test_block_only_names_are_canonical():
    assert set(NAMES.values()) >= BLOCK_ONLY
