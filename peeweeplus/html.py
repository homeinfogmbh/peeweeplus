"""Sanitizing HTML."""

from functools import lru_cache
from html import unescape
from typing import Iterator

from lxml.etree import ParserError, XMLSyntaxError
from lxml.html import Element, document_fromstring, tostring
from lxml.html.clean import Cleaner


__all__ = ["ALLOWED_TAGS", "CLEANER", "sanitize"]


ALLOWED_TAGS = {
    "a",
    "b",
    "br",
    "div",
    "em",
    "font",
    "i",
    "li",
    "ol",
    "p",
    "span",
}
CLEANER = Cleaner(allow_tags=ALLOWED_TAGS, remove_unknown_tags=False)


def get_html_strings(element: Element) -> Iterator[str]:
    """Yields HTML-text from the <div> returned by Cleaner.clean_html().

    Older libxml2 versions wrap loose text in <p>…</p> inside that <div>,
    newer ones put it directly into the <div>. Both wrappers are dropped.
    """

    container = element
    children = element.getchildren()

    if (
        not (element.text or "").strip()
        and len(children) == 1
        and children[0].tag == "p"
        and not (children[0].tail or "").strip()
    ):
        container = children[0]

    if container.text:
        yield container.text

    for child in container.iterchildren():
        yield tostring(child).decode()  # Includes the child's tail text.


@lru_cache(maxsize=None)
def sanitize(text: str, *, cleaner: Cleaner = CLEANER) -> str:
    """Sanitizes the respective HTML text."""

    try:
        doc = document_fromstring(text)
    except (ParserError, XMLSyntaxError):  # Probably not HTML text.
        return text

    return "".join(map(unescape, get_html_strings(cleaner.clean_html(doc))))
