"""``markextend css``, ``js`` and ``guide``: the files a site takes from the package."""

import argparse
import sys
from collections.abc import Sequence

from markextend.guide import guide_source
from markextend.script import script
from markextend.stylesheet import stylesheet
from markextend.theme import Theme

__all__ = ["main"]


def main(arguments: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="markextend", description="The files a site takes from markextend.")
    commands = parser.add_subparsers(dest="command", required=True)
    css = commands.add_parser("css", help="write the style sheet")
    css.add_argument("--prefix", default="mx-", help="the prefix of the classes (default: %(default)s)")
    css.add_argument("--scope", help="the selector around a rendered text (default: the prefix, .mx)")
    commands.add_parser(
        "js", help="write the script that typesets the formulas with KaTeX and plays the videos"
    )
    guide = commands.add_parser("guide", help="write the Markdown of the help for writers")
    guide.add_argument("language", nargs="?", choices=("fr", "en"), default="fr")
    length = guide.add_mutually_exclusive_group()
    length.add_argument("--short", action="store_true", help="the list to keep at hand, not the page")
    length.add_argument("--cheatsheet", action="store_true", help="a few lines of examples, not the page")
    given = parser.parse_args(arguments)
    if given.command == "guide":
        sys.stdout.write(guide_source(given.language, short=given.short, cheatsheet=given.cheatsheet))
        return 0
    if given.command == "js":
        sys.stdout.write(script())
        return 0
    try:
        sys.stdout.write(stylesheet(Theme(given.prefix), scope=given.scope))
    except ValueError as error:
        parser.error(str(error))
    return 0
