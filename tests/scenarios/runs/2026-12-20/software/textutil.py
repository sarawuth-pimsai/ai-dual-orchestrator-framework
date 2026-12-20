"""Small text utilities (standard library only)."""

import re


def slugify(text: str) -> str:
    """Return a lowercase hyphen-separated slug of ``text``.

    Letters and digits are kept; each run of other characters becomes one
    hyphen; no leading or trailing hyphen. Empty or all-symbol input gives "".
    Raises TypeError if ``text`` is not a str.
    """
    if not isinstance(text, str):
        raise TypeError("slugify expects str, got %s" % type(text).__name__)
    return re.sub(r"[\W_]+", "-", text.lower()).strip("-")
