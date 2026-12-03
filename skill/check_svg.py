"""Find the mistakes in an SVG drawing that can be measured. Takes about a second.

    python check_svg.py banner.svg [another.svg ...]

A model that draws quickly makes mistakes a ruler can find: words wider than their box, a font
that is too small, an object cut off by the edge of the picture. Looking at a rendered picture
finds them too, but that takes minutes, and it is not possible everywhere (Codex cannot open a
browser inside its sandbox). This script measures instead.

Every problem is one line that names the line in the file:

    ERROR  must be fixed
    WARN   worth a look; it may be fine

The last line is PASS or FAIL, and the exit code is 1 when any file has an error.

What it cannot judge is whether the picture is good: it does not know if the main object has
enough detail, or if it looks like what it is meant to be.

The width of a line of words is an estimate (a Chinese character is as wide as the font size, a
Latin letter about half of that), so words that only just fit are reported as a warning.
"""
import math
import re
import sys
import xml.parsers.expat
from dataclasses import dataclass
from pathlib import Path

# The numbers come from drawing_skill.md.
SMALLEST_FONT = 12     # section 4: nothing on a picture is smaller than this
ROOM_IN_A_BOX = 14     # section 4: words keep this much room on each side of their box
EDGE_MARGIN = 16       # section 6: the main object and its companion stay this far inside every edge

TIGHT = 8              # less room than this is reported; the width of words is only an estimate
BACKGROUND_SHARE = 0.85  # a rectangle that covers this much of the picture is the background
SHADOW_OPACITY = 0.3   # fainter than this is a shadow, and a shadow may be cut by an edge
SOLID_OPACITY = 0.9    # at least this solid, a shape hides the words under it
HIDDEN_SHARE = 0.12    # words with more than this share of their letters under a later shape are reported

NUMBER = re.compile(r"[-+]?(?:\d*\.\d+|\d+\.?)(?:[eE][-+]?\d+)?")
COLOUR_IN_USE = re.compile(r"(?:fill|stroke|stop-color|flood-color|color)\s*[=:]\s*[\"']?\s*#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b")
NOT_DRAWN = {"defs", "clipPath", "mask", "marker", "pattern", "symbol", "linearGradient", "radialGradient",
             "filter", "style", "title", "desc", "metadata"}
INHERITED = ("font-size", "font-weight", "font-family", "letter-spacing", "text-anchor", "fill", "stroke",
             "stroke-width", "dominant-baseline")
EDGES = ("left", "top", "right", "bottom")
IDENTITY = (1.0, 0.0, 0.0, 1.0, 0.0, 0.0)


# ---------------------------------------------------------------- reading the file

class Node:
    """One element of the file. `content` keeps child elements and pieces of text in their order."""

    def __init__(self, tag, attributes, line):
        self.tag = tag.split(":")[-1]
        self.attributes = attributes
        self.line = line
        self.content = []

    def get(self, name, default=None):
        return self.attributes.get(name, default)

    def children(self):
        return [item for item in self.content if isinstance(item, Node)]

    def everything_inside(self):
        for child in self.children():
            yield child
            yield from child.everything_inside()

    def words(self):
        return "".join(item if isinstance(item, str) else item.words() for item in self.content)


def read(path):
    """The file as a tree of Node. The standard library's ElementTree does not keep line numbers."""
    parser = xml.parsers.expat.ParserCreate()
    roots, open_nodes = [], []

    def start(tag, attributes):
        node = Node(tag, attributes, parser.CurrentLineNumber)
        (open_nodes[-1].content if open_nodes else roots).append(node)
        open_nodes.append(node)

    def text(data):
        if open_nodes:
            open_nodes[-1].content.append(data)

    parser.StartElementHandler = start
    parser.EndElementHandler = lambda tag: open_nodes.pop()
    parser.CharacterDataHandler = text
    with open(path, "rb") as file:
        parser.ParseFile(file)
    return roots[0]


def number(text, default=0.0, whole=None):
    """The first number in an attribute. "50%" means that share of `whole`."""
    found = NUMBER.search(str(text)) if text is not None else None
    if not found:
        return default
    value = float(found.group())
    return value * whole / 100 if whole is not None and "%" in str(text) else value


# ---------------------------------------------------------------- moving, turning and scaling
# A matrix (a, b, c, d, e, f) moves the point (x, y) to (a*x + c*y + e, b*x + d*y + f), as in SVG.

def combine(outer, inner):
    a1, b1, c1, d1, e1, f1 = outer
    a2, b2, c2, d2, e2, f2 = inner
    return (a1 * a2 + c1 * b2, b1 * a2 + d1 * b2, a1 * c2 + c1 * d2, b1 * c2 + d1 * d2,
            a1 * e2 + c1 * f2 + e1, b1 * e2 + d1 * f2 + f1)


def move(matrix, point):
    a, b, c, d, e, f = matrix
    return (a * point[0] + c * point[1] + e, b * point[0] + d * point[1] + f)


def undo(matrix):
    a, b, c, d, e, f = matrix
    size = a * d - b * c
    if abs(size) < 1e-9:
        return IDENTITY
    return (d / size, -b / size, -c / size, a / size, (c * f - d * e) / size, (b * e - a * f) / size)


def scale_of(matrix):
    return math.sqrt(abs(matrix[0] * matrix[3] - matrix[1] * matrix[2]))


def matrix_of(transform):
    matrix = IDENTITY
    for name, inside in re.findall(r"(matrix|translate|scale|rotate|skewX|skewY)\s*\(([^)]*)\)", transform or ""):
        v = [float(n) for n in NUMBER.findall(inside)]
        if not v:
            continue
        if name == "translate":
            step = (1, 0, 0, 1, v[0], v[1] if len(v) > 1 else 0)
        elif name == "scale":
            step = (v[0], 0, 0, v[1] if len(v) > 1 else v[0], 0, 0)
        elif name == "rotate":
            cos, sin = math.cos(math.radians(v[0])), math.sin(math.radians(v[0]))
            step = (cos, sin, -sin, cos, 0, 0)
            if len(v) >= 3:  # turn around the point (v[1], v[2]) and not around the corner of the picture
                step = combine(combine((1, 0, 0, 1, v[1], v[2]), step), (1, 0, 0, 1, -v[1], -v[2]))
        elif name == "matrix" and len(v) >= 6:
            step = tuple(v[:6])
        elif name == "skewX":
            step = (1, 0, math.tan(math.radians(v[0])), 1, 0, 0)
        elif name == "skewY":
            step = (1, math.tan(math.radians(v[0])), 0, 1, 0, 0)
        else:
            continue
        matrix = combine(matrix, step)
    return matrix


# ---------------------------------------------------------------- colours, fonts and other style

def declarations(text):
    pairs = (part.split(":", 1) for part in (text or "").split(";") if ":" in part)
    return {name.strip(): value.strip() for name, value in pairs}


def rules_in_style_blocks(root):
    """{".name" or "tag": {property: value}} from every <style> in the file."""
    rules = {}
    for node in root.everything_inside():
        if node.tag != "style":
            continue
        css = re.sub(r"/\*.*?\*/", "", node.words(), flags=re.S)
        for selectors, body in re.findall(r"([^{}]+)\{([^}]*)\}", css):
            for selector in selectors.split(","):
                rules.setdefault(selector.strip(), {}).update(declarations(body))
    return rules


def own_style(node, rules):
    """What this element says about itself: attributes, then its classes, then its style attribute."""
    style = dict(node.attributes)
    style.update(rules.get(node.tag, {}))
    for name in node.get("class", "").split():
        style.update(rules.get("." + name, {}))
    style.update(declarations(node.get("style")))
    return style


def passed_down(parent, own):
    """The style an element ends up with: its own where it says something, otherwise its parent's."""
    style = dict(parent)
    for name in INHERITED:
        if name in own:
            style[name] = own[name]
    size = str(own.get("font-size", ""))
    if size.endswith("em") or size.endswith("%"):  # relative to the parent's size
        style["font-size"] = str(number(parent.get("font-size"), 16.0) * number(size) / (100 if "%" in size else 1))
    return style


def length(text, font_size):
    """A length such as "12", "12px" or "1.2em"."""
    return number(text) * (font_size if str(text or "").strip().endswith("em") else 1)


def letter_width(letter, style):
    """About how wide one letter is, in pixels."""
    size = number(style.get("font-size"), 16.0)
    family = style.get("font-family", "").lower()
    if ord(letter) >= 0x2E80:  # Chinese, Japanese and full-width punctuation fill a square
        return size
    if re.search(r"mono|consolas|menlo|courier", family):
        return size * 0.6
    if letter in " ijl.,:;'|!":
        share = 0.28
    elif letter in "ftrI()[]-/\\\"":
        share = 0.36
    elif letter in "mwMW@%" or letter in "→←↑↓…—✓":
        share = 0.88
    elif letter.isupper():
        share = 0.68
    else:
        share = 0.56
    first_font = family.split(",")[0]
    if "serif" in first_font and "sans" not in first_font or re.search(r"georgia|times|song|ming", first_font):
        share *= 1.12
    weight = style.get("font-weight", "400")
    if weight in ("bold", "bolder") or number(weight, 400) >= 600:
        share *= 1.07
    return size * share


# ---------------------------------------------------------------- what is on the picture

@dataclass
class Cover:
    """A solid rectangle, circle or ellipse. Whatever was drawn before it and lies under it cannot be seen."""
    line: int
    tag: str
    order: int
    back: tuple      # from the picture to the shape's own coordinates
    place: tuple     # rect: (x, y, width, height); circle and ellipse: (centre x, centre y, radius x, radius y)

    def holds(self, point):
        x, y = move(self.back, point)
        a, b, c, d = self.place
        if self.tag == "rect":
            return a <= x <= a + c and b <= y <= b + d
        return c > 0 and d > 0 and ((x - a) / c) ** 2 + ((y - b) / d) ** 2 <= 1


@dataclass
class Words:
    """One line of words, as it lies on the picture."""
    line: int
    text: str
    size: float      # font size on the picture, after any scaling
    width: float
    corners: list    # its four corners on the picture
    probe: tuple     # a point just inside where the words start; the box around this point is their box
    matrix: tuple    # from the coordinates the words were written in to the picture
    box: tuple       # (left, top, right, bottom) in the coordinates the words were written in
    order: int       # its place in the file; what comes later is painted on top
    window: Cover    # the rectangle of the clip path the words are under, or None; outside it they do not show

    def letters(self):
        """36 points spread over the letters, on the picture."""
        left, top, right, bottom = self.box
        return [move(self.matrix, (left + (right - left) * (column + 0.5) / 12, top + (bottom - top) * row))
                for row in (0.25, 0.5, 0.75) for column in range(12)]


@dataclass
class Box:
    """A <rect> that words may sit in."""
    line: int
    matrix: tuple
    x: float
    y: float
    w: float
    h: float
    order: int       # its place in the file; what comes later is painted on top


@dataclass
class Shape:
    line: int
    tag: str
    outlined: bool
    is_a_line: bool  # a stroke with nothing filled in: a rope, a road, a rod
    reach: tuple     # (left, top, right, bottom) on the picture


def lines_of_words(node, style, rules):
    """Each line inside a <text>: [x, y, [(words, style), ...]]. A <tspan> with x or y starts a line."""
    size = number(style.get("font-size"), 16.0)
    lines = [[number(node.get("x")) + number(node.get("dx")), number(node.get("y")) + length(node.get("dy"), size), []]]
    for item in node.content:
        if isinstance(item, str):
            lines[-1][2].append((item, style))
            continue
        item_style = passed_down(style, own_style(item, rules))
        if "x" in item.attributes or "y" in item.attributes:
            item_size = number(item_style.get("font-size"), 16.0)
            x = number(item.get("x"), lines[0][0]) + number(item.get("dx"))
            y = (number(item.get("y")) if "y" in item.attributes else lines[-1][1]) + length(item.get("dy"), item_size)
            lines.append([x, y, []])
        lines[-1][2].append((item.words(), item_style))
    return lines


def measure(runs):
    """The words of one line as a browser shows them (spaces collapsed), and about how wide they are."""
    letters = []
    for words, style in runs:
        for letter in words:
            if not letter.isspace():
                letters.append((letter, style))
            elif letters and letters[-1][0] != " ":
                letters.append((" ", style))
    while letters and letters[-1][0] == " ":
        letters.pop()
    width = sum(letter_width(letter, style) for letter, style in letters)
    width += sum(length(style.get("letter-spacing"), number(style.get("font-size"), 16.0)) for _, style in letters[:-1])
    return "".join(letter for letter, _ in letters), width


def path_points(d):
    """The points a path goes through, plus the middle of each curve, in the path's own coordinates."""
    tokens = re.findall(r"[MmLlHhVvCcSsQqTtAaZz]|" + NUMBER.pattern, d or "")
    how_many = {"M": 2, "L": 2, "T": 2, "H": 1, "V": 1, "C": 6, "S": 4, "Q": 4, "A": 7}
    points, here, start, command, i = [], (0.0, 0.0), (0.0, 0.0), "", 0
    while i < len(tokens):
        if tokens[i].isalpha():
            command = tokens[i]
            i += 1
            if command in "Zz":
                here = start
            continue
        if not command or command in "Zz":
            break
        count = how_many[command.upper()]
        v = [float(n) for n in tokens[i:i + count]]
        if len(v) < count:
            break
        i += count
        relative = command.islower()
        kind = command.upper()
        if kind == "H":
            end = (v[0] + (here[0] if relative else 0), here[1])
        elif kind == "V":
            end = (here[0], v[0] + (here[1] if relative else 0))
        else:
            end = (v[-2] + (here[0] if relative else 0), v[-1] + (here[1] if relative else 0))
        if kind in "CSQ":  # a curve can bulge past both of its ends, so keep its middle too
            controls = [(v[k] + (here[0] if relative else 0), v[k + 1] + (here[1] if relative else 0))
                        for k in range(0, count - 2, 2)]
            if kind == "C":
                points.append(tuple((here[k] + 3 * controls[0][k] + 3 * controls[1][k] + end[k]) / 8 for k in (0, 1)))
            else:
                points.append(tuple((here[k] + 2 * controls[-1][k] + end[k]) / 4 for k in (0, 1)))
        points.append(end)
        if kind == "M":
            start = end
            command = "l" if relative else "L"  # more pairs after a move are lines
        here = end
    return points


def reach_on_the_picture(node, matrix, width, height):
    """How far a shape reaches once it is placed on the picture: (left, top, right, bottom), or None."""
    get = node.get
    if node.tag in ("circle", "ellipse"):
        rx = number(get("r")) if node.tag == "circle" else number(get("rx"))
        ry = number(get("r")) if node.tag == "circle" else number(get("ry"))
        x, y = move(matrix, (number(get("cx")), number(get("cy"))))
        half_width, half_height = math.hypot(rx * matrix[0], ry * matrix[2]), math.hypot(rx * matrix[1], ry * matrix[3])
        return (x - half_width, y - half_height, x + half_width, y + half_height)
    if node.tag == "rect":
        x, y = number(get("x"), 0, width), number(get("y"), 0, height)
        w, h = number(get("width"), 0, width), number(get("height"), 0, height)
        r = min(number(get("rx"), number(get("ry"))), w / 2, h / 2)
        # A rounded corner reaches less far than a square one: measure from the middle of each corner's circle.
        centres = [move(matrix, (cx, cy)) for cx in (x + r, x + w - r) for cy in (y + r, y + h - r)]
        left, top, right, bottom = reach_of(centres)
        r *= scale_of(matrix)
        return (left - r, top - r, right + r, bottom + r)
    if node.tag == "line":
        points = [(number(get("x1")), number(get("y1"))), (number(get("x2")), number(get("y2")))]
    elif node.tag in ("polygon", "polyline"):
        values = [float(n) for n in NUMBER.findall(get("points", ""))]
        points = [(values[k], values[k + 1]) for k in range(0, len(values) - 1, 2)]
    else:
        points = path_points(get("d"))
    return reach_of([move(matrix, point) for point in points]) if points else None


def reach_of(points):
    return (min(p[0] for p in points), min(p[1] for p in points), max(p[0] for p in points), max(p[1] for p in points))


class Picture:
    """Everything the checks need: the size of the picture, its words, its boxes and its shapes."""

    def __init__(self, root):
        self.root = root
        view = [float(n) for n in NUMBER.findall(root.get("viewBox", ""))]
        self.width = view[2] if len(view) == 4 else number(root.get("width"))
        self.height = view[3] if len(view) == 4 else number(root.get("height"))
        self.rules = rules_in_style_blocks(root)
        self.clip_paths = {node.get("id"): node for node in root.everything_inside() if node.tag == "clipPath"}
        self.words, self.boxes, self.shapes, self.covers = [], [], [], []
        self.order = 0
        for child in root.children():
            self.collect(child, IDENTITY, passed_down({}, own_style(root, self.rules)), 1.0, False, None)

    def clips_to_the_whole_picture(self, reference):
        """True for a clip path that is just the picture's own rounded outline."""
        found = re.search(r"#([^)\s\"']+)", reference)
        shapes = self.clip_paths[found.group(1)].children() if found and found.group(1) in self.clip_paths else []
        if len(shapes) != 1 or shapes[0].tag != "rect":
            return False
        rect = shapes[0]
        return (number(rect.get("width"), 0, self.width) >= self.width - 1
                and number(rect.get("height"), 0, self.height) >= self.height - 1
                and abs(number(rect.get("x"))) <= 1 and abs(number(rect.get("y"))) <= 1)

    def window_of(self, reference, matrix):
        """A clip path that is one plain rectangle, as a Cover. None for every other clip path."""
        found = re.search(r"#([^)\s\"']+)", reference)
        shapes = self.clip_paths[found.group(1)].children() if found and found.group(1) in self.clip_paths else []
        if len(shapes) != 1 or shapes[0].tag != "rect" or shapes[0].get("transform"):
            return None
        rect = shapes[0]
        return Cover(rect.line, "rect", 0, undo(matrix),
                     (number(rect.get("x"), 0, self.width), number(rect.get("y"), 0, self.height),
                      number(rect.get("width"), 0, self.width), number(rect.get("height"), 0, self.height)))

    def collect(self, node, matrix, style, opacity, clipped, window):
        if node.tag in NOT_DRAWN:
            return
        self.order += 1
        own = own_style(node, self.rules)
        style = passed_down(style, own)
        matrix = combine(matrix, matrix_of(node.get("transform")))
        opacity *= number(own.get("opacity"), 1.0)
        if own.get("clip-path") and not self.clips_to_the_whole_picture(own["clip-path"]):
            clipped = True  # cut on purpose by its own clip path, so the edges of the picture do not matter
            window = self.window_of(own["clip-path"], matrix) or window
        if node.tag == "svg":  # a picture inside the picture: it has its own coordinates and cuts what leaves it
            view = [float(n) for n in NUMBER.findall(node.get("viewBox", ""))]
            matrix = combine(matrix, (1, 0, 0, 1, number(node.get("x")), number(node.get("y"))))
            if len(view) == 4 and view[2] and view[3]:
                matrix = combine(matrix, (number(node.get("width"), view[2]) / view[2], 0, 0,
                                          number(node.get("height"), view[3]) / view[3], 0, 0))
                matrix = combine(matrix, (1, 0, 0, 1, -view[0], -view[1]))
            clipped = True
        if node.tag == "text":
            self.add_words(node, matrix, style, window)
            return
        if node.tag in ("rect", "circle", "ellipse", "line", "polygon", "polyline", "path"):
            self.add_shape(node, matrix, style, opacity * number(own.get("fill-opacity"), 1.0), clipped)
        for child in node.children():
            self.collect(child, matrix, style, opacity, clipped, window)

    def add_words(self, node, matrix, style, window):
        middle_line = style.get("dominant-baseline") in ("middle", "central")
        for x, y, runs in lines_of_words(node, style, self.rules):
            text, width = measure(runs)
            if not text:
                continue
            size = max(number(run_style.get("font-size"), 16.0) for _, run_style in runs)
            anchor = style.get("text-anchor", "start")
            left = x - (width / 2 if anchor == "middle" else width if anchor == "end" else 0)
            top, bottom = (y - size / 2, y + size / 2) if middle_line else (y - size * 0.85, y + size * 0.15)
            inside = min(width / 2, size * 0.6)
            probe_x = x if anchor == "middle" else x - inside if anchor == "end" else x + inside
            corners = [(left, top), (left + width, top), (left + width, bottom), (left, bottom)]
            self.words.append(Words(node.line, text, size * scale_of(matrix), width * scale_of(matrix),
                                    [move(matrix, corner) for corner in corners],
                                    move(matrix, (probe_x, (top + bottom) / 2)), matrix,
                                    (left, top, left + width, bottom), self.order, window))

    def add_shape(self, node, matrix, style, opacity, clipped):
        reach = reach_on_the_picture(node, matrix, self.width, self.height)
        if reach is None or opacity < SHADOW_OPACITY:
            return
        outlined = style.get("stroke", "none") not in ("none", "transparent") and number(style.get("stroke-width"), 1.0) > 0
        filled = style.get("fill", "black") not in ("none", "transparent")
        is_background = (reach[2] - reach[0]) * (reach[3] - reach[1]) >= BACKGROUND_SHARE * self.width * self.height
        if node.tag == "rect" and not is_background and (filled or outlined):
            self.boxes.append(Box(node.line, matrix, number(node.get("x"), 0, self.width), number(node.get("y"), 0, self.height),
                                  number(node.get("width"), 0, self.width), number(node.get("height"), 0, self.height),
                                  self.order))
        if filled and opacity >= SOLID_OPACITY and not clipped and not is_background and node.tag in ("rect", "circle", "ellipse"):
            get, edge = node.get, number(style.get("stroke-width"), 1.0) / 2 if outlined else 0  # the outline hides things too
            if node.tag == "rect":
                place = (number(get("x"), 0, self.width) - edge, number(get("y"), 0, self.height) - edge,
                         number(get("width"), 0, self.width) + 2 * edge, number(get("height"), 0, self.height) + 2 * edge)
            else:
                radius = number(get("r"))
                place = (number(get("cx")), number(get("cy")), number(get("rx"), radius) + edge, number(get("ry"), radius) + edge)
            self.covers.append(Cover(node.line, node.tag, self.order, undo(matrix), place))
        # Only an outline or a filled rectangle counts as an object. Circles and other shapes with no
        # outline are background blobs, hills and shadows, and those may leave the picture.
        if not clipped and not is_background and (outlined or (node.tag == "rect" and filled)):
            is_a_line = node.tag in ("line", "polyline") or (node.tag == "path" and not filled)
            self.shapes.append(Shape(node.line, node.tag, outlined, is_a_line, reach))


# ---------------------------------------------------------------- the checks

def check_the_file_itself(root):
    problems = []
    view = [float(n) for n in NUMBER.findall(root.get("viewBox", ""))]
    if root.tag != "svg":
        problems.append(("ERROR", root.line, "the outermost element is <%s>, not <svg>" % root.tag))
    if len(view) != 4 or root.get("width") is None or root.get("height") is None:
        problems.append(("ERROR", root.line, "<svg> needs width, height and viewBox, all three"))
    elif view[:2] != [0, 0] or view[2] != number(root.get("width")) or view[3] != number(root.get("height")):
        problems.append(("ERROR", root.line, 'width="%s" height="%s" and viewBox="%s" do not agree; write viewBox="0 0 width height"'
                         % (root.get("width"), root.get("height"), root.get("viewBox"))))
    top_level = {child.tag for child in root.children()}
    for tag in ("title", "desc"):
        if tag not in top_level:
            problems.append(("ERROR", root.line, "there is no <%s> right inside <svg>; screen readers need it" % tag))
    for node in root.everything_inside():
        link = node.get("href") or node.get("xlink:href") or ""
        if node.tag in ("script", "foreignObject") or (node.tag == "image" and not link.startswith("data:")):
            problems.append(("ERROR", node.line, "<%s> is not allowed: the file has to show by itself, and GitHub removes this" % node.tag))
        elif re.match(r"(https?:)?//", link):
            problems.append(("ERROR", node.line, "this points at %s; nothing may be loaded from outside the file" % link[:60]))
        elif node.tag == "style" and re.search(r"@import|url\(\s*[\"']?(https?:)?//", node.words()):
            problems.append(("ERROR", node.line, "the <style> loads something from outside the file (a web font?); use the font lists from the rules"))
    return problems


def share_that_overlaps(first, second):
    """How much of the smaller of two lines of words lies on the other one, from 0 to 1."""
    along_first = [move(undo(first.matrix), corner) for corner in second.corners]
    turn = math.degrees(math.atan2(along_first[1][1] - along_first[0][1], along_first[1][0] - along_first[0][0]))
    if abs(turn) > 3:
        return 0.0  # turned against each other: crossing lines of words are judged by eye, not here
    a, b = first.box, reach_of(along_first)
    # Letters do not fill the whole height of their line; without the trim, two close lines count as touching.
    a = (a[0], a[1] + 0.15 * (a[3] - a[1]), a[2], a[3] - 0.15 * (a[3] - a[1]))
    b = (b[0], b[1] + 0.15 * (b[3] - b[1]), b[2], b[3] - 0.15 * (b[3] - b[1]))
    shared = max(0, min(a[2], b[2]) - max(a[0], b[0])) * max(0, min(a[3], b[3]) - max(a[1], b[1]))
    smaller = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1]))
    return shared / smaller if smaller > 0 else 0.0


def check_the_words(picture):
    problems = []
    width, height = picture.width, picture.height
    for words in picture.words:
        quoted = '"%s"' % (words.text if len(words.text) <= 24 else words.text[:22] + "...")
        if words.size < SMALLEST_FONT - 0.01:
            problems.append(("ERROR", words.line, "%s is %g px; nothing may be smaller than %d px" % (quoted, round(words.size, 1), SMALLEST_FONT)))
        left, top, right, bottom = reach_of(words.corners)
        past = max(-left, -top, right - width, bottom - height)
        if past > 1:
            problems.append(("ERROR", words.line, "%s runs about %d px off the picture; shorten it or move it" % (quoted, math.ceil(past))))

        # The box these words sit in: the last rectangle painted under the point where they start.
        # Not the smallest one there. A phone lying over a clothes hanger has the hanger's bar under
        # its screen too, and words on the screen have nothing to do with that bar.
        under = []
        for box in picture.boxes:
            x, y = move(undo(box.matrix), words.probe)
            tall_enough = box.h * scale_of(box.matrix) >= 0.8 * words.size
            if box.order < words.order and box.x <= x <= box.x + box.w and box.y <= y <= box.y + box.h and tall_enough:
                under.append(box)
        if not under:
            continue
        box = max(under, key=lambda box: box.order)
        in_the_box = [move(undo(box.matrix), corner) for corner in words.corners]
        turn = math.degrees(math.atan2(in_the_box[1][1] - in_the_box[0][1], in_the_box[1][0] - in_the_box[0][0]))
        if abs(turn) > 3:
            continue  # the words are turned against the box; measuring them along the box would mean nothing
        left, top, right, bottom = reach_of(in_the_box)
        scale = scale_of(box.matrix)
        over = max(box.x - left, right - (box.x + box.w)) * scale
        where = "the box on line %d, %d px wide" % (box.line, round(box.w * scale))
        if over > 0.5:
            problems.append(("ERROR", words.line, "%s is about %d px wide and runs %d px past the side of its box (%s). "
                             "Shorten the words, widen the box, or use a smaller font (not under %d px); leave %d px on each side"
                             % (quoted, round(words.width), math.ceil(over), where, SMALLEST_FONT, ROOM_IN_A_BOX)))
        elif -over < TIGHT:
            problems.append(("WARN", words.line, "%s has only about %d px of room at the side of its box (%s); the rule is %d px"
                             % (quoted, max(0, round(-over)), where, ROOM_IN_A_BOX)))
        if max(box.y - top, bottom - (box.y + box.h)) * scale > 2:
            problems.append(("WARN", words.line, "%s sticks out of the top or bottom of its box (the box on line %d)" % (quoted, box.line)))

    # words that do not show: cut off by a clip path, or under a solid shape that is drawn after them
    for words in picture.words:
        letters = words.letters()
        quoted = '"%s"' % (words.text if len(words.text) <= 24 else words.text[:22] + "...")
        if words.window and sum(1 for point in letters if not words.window.holds(point)) > HIDDEN_SHARE * len(letters):
            problems.append(("ERROR", words.line, "%s is partly cut off by the clip path it is under (the rectangle on line %d). "
                             "Move the words inside that rectangle, or shorten them" % (quoted, words.window.line)))
        for cover in picture.covers:
            if cover.order > words.order and sum(1 for point in letters if cover.holds(point)) > HIDDEN_SHARE * len(letters):
                problems.append(("ERROR", words.line, "%s is partly hidden by the <%s> on line %d, which is drawn after it. "
                                 "Move the words, or draw them after that shape" % (quoted, cover.tag, cover.line)))
                break

    # the same words twice
    # Rows of a table repeat on purpose and share one font size, so only a repeat in another size counts.
    seen = {}
    for words in picture.words:
        if len(words.text) >= 2:
            seen.setdefault(words.text, []).append(words)
    for text, copies in seen.items():
        if len({round(words.size) for words in copies}) > 1:
            problems.append(("WARN", copies[0].line, 'the words "%s" are written %d times (lines %s); say each thing once'
                             % (text[:24], len(copies), ", ".join(str(words.line) for words in copies))))

    # words on top of other words
    for index, first in enumerate(picture.words):
        for second in picture.words[index + 1:]:
            if first.text != second.text and share_that_overlaps(first, second) > 0.25:
                problems.append(("ERROR", second.line, '"%s" lies on top of "%s" (line %d), so neither can be read. Move one of them, '
                                 "or take one away" % (second.text[:18], first.text[:18], first.line)))
    return problems


def check_the_edges(picture):
    """Objects cut off by an edge of the picture, and outlined objects that come too close to one."""
    problems = []
    limits = (0, 0, picture.width, picture.height)
    for index, edge in enumerate(EDGES):
        cut, close = [], []
        for shape in picture.shapes:
            past = limits[index] - shape.reach[index] if index < 2 else shape.reach[index] - limits[index]
            if past > 0.5:
                cut.append((past, shape))
            elif shape.outlined and past > -EDGE_MARGIN:
                close.append((-past, shape))
        lines_that_leave = [pair for pair in cut if pair[1].is_a_line]
        cut = [pair for pair in cut if not pair[1].is_a_line]
        if lines_that_leave:
            past, longest = max(lines_that_leave, key=lambda pair: pair[0])
            problems.append(("WARN", longest.line, "this line runs off the %s edge of the picture. That is fine for something that hangs "
                             "from above or a road that leads away; anything else should stay %d px inside" % (edge, EDGE_MARGIN)))
        if cut:
            cut.sort(key=lambda pair: -pair[0])
            past, worst = cut[0]
            others = sorted({shape.line for _, shape in cut[1:]} - {worst.line})
            also = " (so do the shapes on lines %s)" % ", ".join(str(n) for n in others[:8]) if others else ""
            problems.append(("ERROR", worst.line, "this <%s> reaches %d px past the %s edge of the picture and is cut off%s. Only the big "
                             "background circles may be cut by an edge: move or shrink the object so that it stays %d px inside"
                             % (worst.tag, math.ceil(past), edge, also, EDGE_MARGIN)))
        elif close:
            gap, nearest = min(close, key=lambda pair: pair[0])
            more = ", and %d more shapes are close too" % (len(close) - 1) if len(close) > 1 else ""
            problems.append(("WARN", nearest.line, "this <%s> comes within %d px of the %s edge%s; the main object and its companion "
                             "should stay %d px inside" % (nearest.tag, round(gap), edge, more, EDGE_MARGIN)))
    return problems


def colours_in_the_rules():
    """The colour codes the rules list. The rules lie next to this script, or one folder up as SKILL.md."""
    here = Path(__file__).resolve().parent
    for rules in (here / "drawing_skill.md", here.parent / "SKILL.md", here.parent / "drawing_skill.md"):
        if rules.is_file():
            return {code.upper() for code in re.findall(r"`(#[0-9A-Fa-f]{6})`", rules.read_text(encoding="utf-8"))}
    return set()


def check_the_colours(raw, allowed):
    first_line = {}
    for line_number, line in enumerate(raw.splitlines(), start=1):
        for code in COLOUR_IN_USE.findall(line):
            code = "".join(letter * 2 for letter in code) if len(code) == 3 else code
            first_line.setdefault("#" + code.upper(), line_number)
    unknown = sorted((line, code) for code, line in first_line.items() if code not in allowed)
    if not allowed or not unknown:
        return []
    return [("WARN", unknown[0][0], "colours that the rules do not list: %s. Use the colour codes of one of the three styles"
             % ", ".join("%s (line %d)" % (code, line) for line, code in unknown[:8]))]


def check(path, allowed_colours):
    """Every problem in one file, as (level, line, message)."""
    try:
        root = read(path)
    except xml.parsers.expat.ExpatError as error:
        return [("ERROR", error.lineno, "the file is not well-formed XML (%s, column %d); nothing else was checked"
                 % (xml.parsers.expat.ErrorString(error.code), error.offset + 1))]
    raw = Path(path).read_text(encoding="utf-8", errors="replace")
    problems = check_the_file_itself(root)
    picture = Picture(root)
    if picture.width <= 0 or picture.height <= 0:
        return problems + [("ERROR", root.line, "the size of the picture is unknown, so nothing was measured")]
    return problems + check_the_words(picture) + check_the_edges(picture) + check_the_colours(raw, allowed_colours)


def main(arguments):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # the messages quote Chinese words
    if not arguments:
        print(__doc__.strip())
        return 2
    allowed_colours = colours_in_the_rules()
    failed = False
    for name in arguments:
        if not Path(name).is_file():
            print("%s\n  ERROR there is no such file" % name)
            failed = True
            continue
        problems = sorted(check(name, allowed_colours), key=lambda problem: (problem[0] != "ERROR", problem[1]))
        errors = sum(1 for level, _, _ in problems if level == "ERROR")
        print("%s: %d errors, %d warnings" % (name, errors, len(problems) - errors))
        for level, line, message in problems:
            print("  %-5s line %d: %s" % (level, line, message))
        failed = failed or errors > 0
    # The limit is said here because this line is read after every run, and the rules only once.
    print("FAIL: fix every ERROR line, then run this again. Three rounds at most: if an ERROR is still here "
          "after the third, stop, hand the picture over, and quote the lines that are left" if failed else "PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
