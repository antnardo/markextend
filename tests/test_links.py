import pytest

from markextend import external_address, from_root


@pytest.mark.parametrize(
    ("typed", "expected"),
    [
        ("/docs/", "/docs/"),
        ("docs/12", "/docs/12"),
        ("./docs/12", "/docs/12"),
        ("../../docs/12", "/docs/12"),
        ("https://example.org/a", "https://example.org/a"),
        ("mailto:a@example.org", "mailto:a@example.org"),
        ("#top", "#top"),
        ("?page=2", "?page=2"),
        ("", ""),
        ("notes.pdf", "/notes.pdf"),
        ("www.example.org", "https://www.example.org"),
        ("example.org/a", "https://example.org/a"),
    ],
)
def test_from_root(typed, expected):
    assert from_root(typed) == expected


@pytest.mark.parametrize(
    ("typed", "expected"),
    [(" www.example.org/ ", "https://www.example.org/"), ("docs/12", "docs/12"), ("", "")],
)
def test_external_address(typed, expected):
    assert external_address(typed) == expected
