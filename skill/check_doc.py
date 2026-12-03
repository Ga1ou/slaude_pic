"""Check the code examples inside drawing_skill.md.

The document teaches by example: two whole drawings and several pieces. An example that no longer
parses, or that has drifted away from the file that was actually rendered and looked at, teaches
the wrong thing. Run this after every change to the document:

    python check_doc.py

- ```svg blocks are whole drawings: each must be well-formed and equal to its file in examples/.
- ```xml blocks are pieces: wrapped in an <svg>, each must be well-formed too.
- Every colour used in the whole drawings must be one the document lists.

Prints one line per problem and ends with PASS or FAIL.
"""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCUMENT = HERE / "drawing_skill.md"
# The whole drawings in the document, in the order they appear, and the file each one was rendered from.
EXAMPLE_FILES = ("banner.svg", "steps.svg")


def problems_in(document):
    blocks = re.findall(r"```(\w+)\n(.*?)```", document, flags=re.S)
    whole = [text for kind, text in blocks if kind == "svg"]
    pieces = [text for kind, text in blocks if kind == "xml"]
    problems = []

    if len(whole) != len(EXAMPLE_FILES):
        problems.append("the document has %d whole drawings, but %d example files are expected"
                        % (len(whole), len(EXAMPLE_FILES)))
    for text, name in zip(whole, EXAMPLE_FILES):
        try:
            root = ET.fromstring(text)
        except ET.ParseError as error:
            problems.append("%s: the copy in the document does not parse (%s)" % (name, error))
            continue
        if (root.get("viewBox") or "").split()[2:] != [root.get("width"), root.get("height")]:
            problems.append("%s: width and height do not match the viewBox" % name)
        if text.strip() != (HERE / "examples" / name).read_text(encoding="utf-8").strip():
            problems.append("%s: the document and examples/%s are no longer the same" % (name, name))

    for number, text in enumerate(pieces, start=1):
        try:
            ET.fromstring("<svg xmlns='http://www.w3.org/2000/svg'>%s</svg>" % text)
        except ET.ParseError as error:
            problems.append("piece %d does not parse (%s)" % (number, error))

    listed = set(re.findall(r"`(#[0-9A-F]{6})`", document))
    used = set(re.findall(r"#[0-9A-F]{6}", "".join(whole)))
    for colour in sorted(used - listed):
        problems.append("the examples use %s, which the document does not list" % colour)

    print("checked %d whole drawings and %d pieces" % (len(whole), len(pieces)))
    return problems


def main():
    problems = problems_in(DOCUMENT.read_text(encoding="utf-8"))
    for problem in problems:
        print("ERROR", problem)
    print("FAIL" if problems else "PASS")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
