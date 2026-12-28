"""Two ready-made corrections of the addresses writers type, for ``Renderer(link=…)``.

A browser resolves ``docs/12`` under the address of the page that shows the text, so the
same text breaks as soon as it is shown elsewhere; and it reads ``www.example.org`` as a
file of the site. Neither is what the writer meant.
"""

import re

__all__ = ["external_address", "from_root"]

_SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:")

# "www." in front, or a name ending in a well-known extension, alone or followed by a path.
# "docs/12" and "notes.pdf" are not sites, hence a list rather than any extension.
_DOMAIN = re.compile(
    r"(?:www\.[a-z0-9-]+(?:\.[a-z0-9-]+)+|(?:[a-z0-9-]+\.)+(?:fr|com|org|net|edu|eu|io|info))"
    r"(?::\d+)?(?:[/?#]|$)",
    re.IGNORECASE,
)


def external_address(address: str) -> str:
    """``www.example.org`` → ``https://www.example.org``; any other address is left alone."""
    address = (address or "").strip()
    return f"https://{address}" if _DOMAIN.match(address) else address


def from_root(address: str) -> str:
    """``docs/12`` → ``/docs/12``: an address without a scheme starts from the root of the site.

    Full addresses, those that start with ``/``, anchors and queries are left alone;
    leading ``./`` and ``../`` are dropped; a bare site name receives ``https://``.
    """
    if not address or address[0] in "/#?" or _SCHEME.match(address):
        return address
    if _DOMAIN.match(address):
        return external_address(address)
    return "/" + re.sub(r"^(?:\.{1,2}/)+", "", address)
