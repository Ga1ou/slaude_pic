"""Draw three bubble tea banners in style A, and one numbered sheet that shows all three.

Usage: python milk_tea.py <output folder>
"""
import sys
from pathlib import Path

BG, INK, GREY, CORAL, MUSTARD = "#F7F5EF", "#1F3B3A", "#5E7472", "#E86A4F", "#E9B44C"
GREEN, BLUE, MINT, CREAM, SKY = "#3E8E7E", "#4E8FA8", "#CFE6DC", "#F8E6B8", "#D6E8EE"
PEACH, TEA, WHITE = "#F6DCD2", "#E9B9A1", "#FFFFFF"

FONTS = """<style>
      .serif { font-family: Georgia, 'Noto Serif TC', 'Noto Serif CJK TC', 'Songti TC', 'PMingLiU', serif; }
      .sans  { font-family: 'Helvetica Neue', Helvetica, Arial, 'Noto Sans TC', 'Noto Sans CJK TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif; }
    </style>"""

# The cup is drawn around the middle of its rim: x = 0 is the centre line, y = 0 is the rim, y = 204 is the bottom.
CUP_SHAPE = "M-76 0 L-58 192 Q-57 204 -45 204 H45 Q57 204 58 192 L76 0 Z"
PEARLS_IN_THE_CUP = (
    [(x, 190) for x in (-42, -21, 0, 21, 42)] + [(x, 171) for x in (-46, -25, -4, 17, 38)]
    + [(x, 153) for x in (-45, -23, -1, 21, 43)])


def pearl(x, y, r=10):
    return ('<circle cx="%s" cy="%s" r="%s" fill="%s"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" opacity="0.55"/>'
            % (x, y, r, INK, x - r * 0.3, y - r * 0.3, r * 0.26, BG))


def cup(number, front, shadow=True, drops=True, straw_shows_through=True):
    """A sealed cup of milk tea with ice, pearls and a fat straw. `front` is drawn on the cup last."""
    drop = ('<path d="M0 -7 C 4 -2, 5.5 1, 5.5 3.5 A5.5 5.5 0 1 1 -5.5 3.5 C -5.5 1, -4 -2, 0 -7 Z" fill="%s" stroke="%s" '
            'stroke-width="2" transform="translate(%%s %%s)"/>' % (SKY, INK))
    ice = ('<rect x="%%s" y="%%s" width="30" height="30" rx="6" fill="%s" fill-opacity="0.8" stroke="%s" stroke-width="2.5" '
           'transform="rotate(%%s %%s %%s)"/>' % (BG, INK))
    return "\n      ".join([
        '<path d="%s" fill="%s" opacity="0.18" transform="translate(9 10)"/>' % (CUP_SHAPE, INK) if shadow else "",
        '<rect x="6" y="-78" width="20" height="74" rx="4" fill="%s" stroke="%s" stroke-width="4" transform="rotate(8 16 0)"/>'
        % (MUSTARD, INK),
        '<path d="%s" fill="%s"/>' % (CUP_SHAPE, WHITE),
        '<g clip-path="url(#cup%s)">' % number,
        '  <rect x="-80" y="26" width="160" height="180" fill="%s"/>' % TEA,
        '  <rect x="-80" y="26" width="160" height="8" fill="%s"/>' % PEACH,
        '  <rect x="6" y="-8" width="20" height="186" fill="%s" opacity="0.45" transform="rotate(8 16 0)"/>' % MUSTARD if straw_shows_through else "",
        '  <path d="M-61 44 L-54 128" stroke="%s" stroke-width="7" stroke-linecap="round" opacity="0.5"/>' % WHITE,
        "  " + ice % (-48, 42, -12, -33, 57) + ice % (-10, 36, 10, 5, 51) + ice % (24, 46, 24, 39, 61),
        "  " + "".join(pearl(x, y) for x, y in PEARLS_IN_THE_CUP),
        "</g>",
        '<path d="%s" fill="none" stroke="%s" stroke-width="4" stroke-linejoin="round"/>' % (CUP_SHAPE, INK),
        '<rect x="-84" y="-12" width="168" height="18" rx="8" fill="%s" stroke="%s" stroke-width="4"/>' % (CORAL, INK),
        drop % (57, 100) + drop % (51, 128) if drops else "",
        front,
    ])


ORDER_STICKER = """<g transform="rotate(-3 2 110)">
        <rect x="-40" y="86" width="84" height="48" rx="8" fill="%s" stroke="%s" stroke-width="3"/>
        <text x="2" y="108" text-anchor="middle" class="serif" font-size="19" font-weight="700" fill="%s">27 號</text>
        <text x="2" y="126" text-anchor="middle" class="sans" font-size="12" fill="%s">大杯 · 外帶</text>
      </g>""" % (WHITE, INK, INK, GREY)

CUP_FACE = """<circle cx="-22" cy="104" r="6" fill="{ink}"/><circle cx="22" cy="104" r="6" fill="{ink}"/>
      <circle cx="-24" cy="102" r="2" fill="{white}"/><circle cx="20" cy="102" r="2" fill="{white}"/>
      <path d="M-8 114 Q0 123 8 114" fill="none" stroke="{ink}" stroke-width="3.5" stroke-linecap="round"/>
      <ellipse cx="-40" cy="116" rx="9" ry="5.5" fill="{coral}" opacity="0.45"/><ellipse cx="40" cy="116" rx="9" ry="5.5" fill="{coral}" opacity="0.45"/>""".format(ink=INK, white=WHITE, coral=CORAL)


def buddy(x, y, r):
    """A pearl with a face."""
    k = r / 24.0
    return "".join([
        '<circle cx="%s" cy="%s" r="%s" fill="%s"/>' % (x, y, r, INK),
        '<path d="M%.1f %.1f A%.1f %.1f 0 0 1 %.1f %.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
        % (x - 17 * k, y - 8 * k, 19 * k, 19 * k, x - 7 * k, y - 17 * k, GREY, 3 * k),
        '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/><circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s"/>'
        % (x - 8 * k, y - 2 * k, 3.2 * k, BG, x + 8 * k, y - 2 * k, 3.2 * k, BG),
        '<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" fill="none" stroke="%s" stroke-width="%.1f" stroke-linecap="round"/>'
        % (x - 6 * k, y + 6 * k, x, y + 12 * k, x + 6 * k, y + 6 * k, BG, 2.6 * k),
        '<ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/><ellipse cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f" fill="%s"/>'
        % (x - 14 * k, y + 6 * k, 4.5 * k, 3 * k, CORAL, x + 14 * k, y + 6 * k, 4.5 * k, 3 * k, CORAL),
    ])


def ground_shadow(x, y, r):
    return '<ellipse cx="%s" cy="%s" rx="%.1f" ry="5" fill="%s" opacity="0.15"/>' % (x + 4, y + r - 1, r * 0.9, INK)


def sparkle(x, y, size):
    return ('<path d="M0 -{s} Q0 0 {s} 0 Q0 0 0 {s} Q0 0 -{s} 0 Q0 0 0 -{s} Z" fill="{fill}" transform="translate({x} {y})"/>'
            .format(s=size, fill=MUSTARD, x=x, y=y))


WORDS = """<text x="64" y="104" class="sans" font-size="15" font-weight="700" letter-spacing="3" fill="{coral}">TAIWAN · EVERYDAY</text>
    <text x="62" y="166" class="serif" font-size="50" font-weight="700" fill="{ink}">珍珠奶茶</text>
    <text x="64" y="206" class="sans" font-size="21" fill="{grey}">一杯冰的，珍珠多一點</text>
    <g class="sans" font-size="15" font-weight="600">
      <rect x="64" y="234" width="96" height="34" rx="17" fill="{peach}"/>
      <text x="112" y="256" text-anchor="middle" fill="{ink}">微冰微糖</text>
      <rect x="172" y="234" width="96" height="34" rx="17" fill="{mint}"/>
      <text x="220" y="256" text-anchor="middle" fill="{ink}">大顆珍珠</text>
      <rect x="280" y="234" width="110" height="34" rx="17" fill="{sky}"/>
      <text x="335" y="256" text-anchor="middle" fill="{ink}">三分鐘一杯</text>
    </g>""".format(coral=CORAL, ink=INK, grey=GREY, peach=PEACH, mint=MINT, sky=SKY)


def real_details():
    """1: the cup alone, with as much real detail as the ticket banner he liked, on a stamp card."""
    stamps = "".join(
        '<circle cx="%.1f" cy="%s" r="9.5" fill="%s" stroke="%s" stroke-width="2.5"/>'
        % (842 + column * 27.5, 258 + row * 28, CORAL if row * 5 + column < 6 else BG, INK)
        + ('<circle cx="%.1f" cy="%s" r="3" fill="%s"/>' % (842 + column * 27.5, 258 + row * 28, BG) if row * 5 + column < 6 else "")
        for row in range(2) for column in range(5))
    return """<!-- 集點卡：十格蓋了六格，墊在杯子後面 -->
    <g transform="rotate(6 897 258)">
      <rect x="822" y="206" width="150" height="104" rx="12" fill="{ink}" opacity="0.18" transform="translate(6 8)"/>
      <rect x="822" y="206" width="150" height="104" rx="12" fill="{white}" stroke="{ink}" stroke-width="4"/>
      <text x="836" y="232" class="serif" font-size="16" font-weight="700" fill="{ink}">集點卡</text>
      <text x="958" y="231" text-anchor="end" class="sans" font-size="12" fill="{grey}">滿 10 送 1</text>
      {stamps}
    </g>
    <!-- 杯子旁邊掉出來的三顆珍珠 -->
    {loose}
    <!-- 主角：封膜的手搖杯，有冰塊、珍珠、粗吸管、號碼貼紙、水珠 -->
    <g transform="translate(742 116) rotate(-6 0 100)">
      {cup}
    </g>""".format(ink=INK, white=WHITE, grey=GREY, stamps=stamps,
                   loose=pearl(664, 322, 9) + pearl(644, 331, 8) + pearl(673, 337, 6), cup=cup(1, ORDER_STICKER))


def on_the_counter():
    """2: the cup standing on a shop counter, under a string of flags."""
    flags = []
    for index, t in enumerate((0.1, 0.233, 0.367, 0.5, 0.633, 0.767, 0.9)):
        x = (1 - t) ** 2 * 584 + 2 * (1 - t) * t * 775 + t ** 2 * 968
        y = (1 - t) ** 2 * 28 + 2 * (1 - t) * t * 48 + t ** 2 * 24
        flags.append('<path d="M%.1f %.1f H%.1f L%.1f %.1f Z" fill="%s" stroke="%s" stroke-width="2.5" stroke-linejoin="round"/>'
                     % (x - 14, y, x + 14, x, y + 24, (CORAL, MUSTARD, GREEN, BLUE)[index % 4], INK))
    straws = "".join(
        '<rect x="%s" y="186" width="9" height="76" rx="3" fill="%s" stroke="%s" stroke-width="2.5" transform="rotate(%s %s 262)"/>'
        % (x, fill, INK, turn, x + 4.5)
        for x, fill, turn in ((880, MUSTARD, -8), (891, GREEN, -2), (902, BLUE, 5), (912, PEACH, 11)))
    return """<!-- 一串三角旗 -->
    <path d="M584 28 Q775 48 968 24" fill="none" stroke="{ink}" stroke-width="3" stroke-linecap="round"/>
    {flags}
    <!-- 櫃台 -->
    <rect x="576" y="306" width="388" height="20" rx="10" fill="{ink}" opacity="0.18" transform="translate(6 8)"/>
    <rect x="576" y="306" width="388" height="20" rx="10" fill="{white}" stroke="{ink}" stroke-width="4"/>
    <!-- 小立牌 -->
    <rect x="598" y="216" width="92" height="90" rx="8" fill="{white}" stroke="{ink}" stroke-width="4"/>
    <text x="644" y="240" text-anchor="middle" class="sans" font-size="13" fill="{grey}">今日</text>
    <text x="644" y="266" text-anchor="middle" class="serif" font-size="19" font-weight="700" fill="{ink}">第二杯</text>
    <text x="644" y="292" text-anchor="middle" class="serif" font-size="20" font-weight="700" fill="{ink}">半價</text>
    <!-- 吸管筒 -->
    {straws}
    <path d="M868 246 H928 L922 300 Q921 306 915 306 H881 Q875 306 874 300 Z" fill="{mint}" stroke="{ink}" stroke-width="4" stroke-linejoin="round"/>
    <!-- 主角：站在櫃台上的杯子 -->
    <g transform="translate(772 143) scale(0.8)">
      {cup}
    </g>""".format(ink=INK, white=WHITE, grey=GREY, mint=MINT, flags="\n    ".join(flags), straws=straws,
                   cup=cup(2, ORDER_STICKER, shadow=False))


def with_characters():
    """3: the cup has a face, and three pearls keep it company."""
    return """<!-- 兩顆閃光 -->
    {sparkles}
    <!-- 地上的兩顆珍珠 -->
    {shadows}
    <!-- 主角：有表情的杯子，封膜上坐著一顆珍珠 -->
    <g transform="translate(748 116) rotate(-4 0 100)">
      {cup}
      {rider}
    </g>
    {buddies}""".format(sparkles=sparkle(646, 112, 13) + sparkle(626, 84, 8),
                        shadows=ground_shadow(852, 304, 24) + ground_shadow(896, 318, 15),
                        cup=cup(3, CUP_FACE, drops=False, straw_shows_through=False), rider=buddy(-46, -27, 15),
                        buddies=buddy(852, 304, 24) + buddy(896, 318, 15))


def banner(number, description, scene, placed=None):
    """One whole banner. `placed` = (x, y, width, height) puts it inside a bigger drawing."""
    size = 'width="1000" height="360"' if placed is None else 'x="%s" y="%s" width="%s" height="%s"' % placed
    return """<svg xmlns="http://www.w3.org/2000/svg" {size} viewBox="0 0 1000 360" role="img" aria-labelledby="t{n} d{n}">
  <title id="t{n}">珍珠奶茶</title>
  <desc id="d{n}">{description}</desc>
  <defs>
    <clipPath id="card{n}"><rect width="1000" height="360" rx="28"/></clipPath>
    <clipPath id="cup{n}"><path d="{shape}"/></clipPath>
    {fonts}
  </defs>
  <g clip-path="url(#card{n})">
    <rect width="1000" height="360" fill="{bg}"/>
    <circle cx="860" cy="70" r="170" fill="{mint}"/>
    <circle cx="540" cy="350" r="120" fill="{cream}"/>
    {scene}
    {words}
  </g>
</svg>
""".format(size=size, n=number, description=description, shape=CUP_SHAPE, fonts=FONTS, bg=BG, mint=MINT, cream=CREAM,
           scene=scene, words=WORDS)


VERSIONS = (
    ("實物細節", "Banner: a sealed cup of bubble tea with ice, pearls, a fat straw and an order sticker, on a stamp card.", real_details),
    ("有場景", "Banner: a cup of bubble tea on a shop counter with a small sign and a straw holder, under a string of flags.", on_the_counter),
    ("有角色", "Banner: a smiling cup of bubble tea with three pearl characters around it.", with_characters),
)


def sheet():
    rows = []
    for index, (caption, description, scene) in enumerate(VERSIONS):
        top = 104 + index * 328
        rows.append("""<circle cx="68" cy="{y}" r="30" fill="{ink}"/>
  <text x="68" y="{number_y}" text-anchor="middle" class="serif" font-size="30" font-weight="700" fill="{bg}">{number}</text>
  <text x="68" y="{caption_y}" text-anchor="middle" class="sans" font-size="15" fill="{grey}">{caption}</text>
  {banner}""".format(y=top + 130, number_y=top + 141, caption_y=top + 186, ink=INK, bg=BG, grey=GREY, number=index + 1,
                     caption=caption, banner=banner(index + 1, description, scene(), placed=(130, top, 840, 302.4))))
    return """<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1100" viewBox="0 0 1000 1100" role="img" aria-labelledby="t d">
  <title id="t">珍珠奶茶，三種畫法</title>
  <desc id="d">Three numbered versions of the same bubble tea banner: real details, a scene, and characters.</desc>
  <defs>{fonts}</defs>
  <rect width="1000" height="1100" fill="{white}"/>
  <text x="38" y="52" class="serif" font-size="30" font-weight="700" fill="{ink}">珍珠奶茶，三種畫法</text>
  <text x="38" y="82" class="sans" font-size="17" fill="{grey}">同樣的字、同樣的配色，只換右邊怎麼畫。報編號就好。</text>
  {rows}
</svg>
""".format(fonts=FONTS, white=WHITE, ink=INK, grey=GREY, rows="\n  ".join(rows))


def main():
    folder = Path(sys.argv[1])
    for index, (_, description, scene) in enumerate(VERSIONS):
        (folder / ("milk_tea_%d.svg" % (index + 1))).write_text(banner(index + 1, description, scene()), encoding="utf-8")
    (folder / "milk_tea_sheet.svg").write_text(sheet(), encoding="utf-8")
    print("wrote", len(VERSIONS), "banners and the sheet to", folder)


if __name__ == "__main__":
    main()
