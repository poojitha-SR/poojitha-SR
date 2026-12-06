"""Generates assets/interests.svg, assets/learning.svg and assets/divider.svg
in the profile's design system (navy, cyan #22D3EE, violet #A78BFA)."""
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1]
SANS = "'Segoe UI', Inter, -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"
CY, VI = "#22D3EE", "#A78BFA"


def defs(w, h):
    return f'''<defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B1020"/><stop offset="1" stop-color="#111827"/></linearGradient>
    <radialGradient id="gc" cx="0.95" cy="0" r="0.6"><stop offset="0" stop-color="{CY}" stop-opacity="0.14"/><stop offset="1" stop-color="{CY}" stop-opacity="0"/></radialGradient>
    <radialGradient id="gv" cx="0" cy="1" r="0.6"><stop offset="0" stop-color="{VI}" stop-opacity="0.12"/><stop offset="1" stop-color="{VI}" stop-opacity="0"/></radialGradient>
    <linearGradient id="ac" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{CY}"/><stop offset="1" stop-color="{VI}"/></linearGradient>
    <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M32 0H0V32" fill="none" stroke="{CY}" stroke-opacity="0.05"/></pattern>
    <clipPath id="r"><rect width="{w}" height="{h}" rx="16"/></clipPath>
  </defs>'''


def frame(w, h, title, desc, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-labelledby="t d">
  <title id="t">{escape(title)}</title>
  <desc id="d">{escape(desc)}</desc>
  {defs(w, h)}
  <g clip-path="url(#r)" font-family="{SANS}">
    <rect width="{w}" height="{h}" fill="url(#bg)"/><rect width="{w}" height="{h}" fill="url(#grid)"/>
    <rect width="{w}" height="{h}" fill="url(#gc)"/><rect width="{w}" height="{h}" fill="url(#gv)"/>
{body}
    <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="none" stroke="#30363D"/>
  </g>
</svg>
'''


# ---- simple, original glyphs (no brand logos), drawn in a 40x40 box ----
def glyph(kind, x, y, c):
    g = f'<g transform="translate({x} {y})" fill="none" stroke="{c}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
    if kind == "py":
        g += f'<rect x="1" y="1" width="38" height="38" rx="9"/><text x="20" y="26" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="700" fill="{c}" stroke="none">py</text>'
    elif kind == "shield":
        g += '<path d="M20 3 L35 9 V19 C35 28 28.5 34.5 20 37 C11.5 34.5 5 28 5 19 V9 Z"/><path d="M14 20 L18.5 24.5 L26.5 15.5"/>'
    elif kind == "ai":
        g += '<path d="M8 10 L20 20 L32 10 M8 30 L20 20 L32 30 M8 10 L8 30 M32 10 L32 30"/>'
        for cx, cy in [(8, 10), (32, 10), (8, 30), (32, 30)]:
            g += f'<circle cx="{cx}" cy="{cy}" r="3.5" fill="#0D1117"/>'
        g += f'<circle cx="20" cy="20" r="5" fill="{c}" stroke="none"/>'
    elif kind == "code":
        g += '<path d="M13 11 L4 20 L13 29 M27 11 L36 20 L27 29 M23 7 L17 33"/>'
    elif kind == "base":
        g += '<rect x="4" y="27" width="32" height="8" rx="2"/><rect x="8" y="16" width="24" height="8" rx="2"/><rect x="12" y="5" width="16" height="8" rx="2"/>'
    elif kind == "puzzle":
        g += '<path d="M6 12 H15 A4 4 0 1 1 23 12 H32 V20 A4 4 0 1 0 32 28 V34 H6 Z"/>'
    elif kind == "build":
        g += '<path d="M24 6 A9 9 0 0 0 16 18 L5 29 A3.5 3.5 0 0 0 10 34 L21 23 A9 9 0 0 0 33 15 L27 19 L21 18 L20 12 Z"/>'
    return g + "</g>"


# ---- interests panel ----
def interests():
    w, h = 900, 300
    tiles = [("py", "Python", "Programming", CY),
             ("shield", "Cybersecurity", "Learning the concepts", VI),
             ("ai", "Artificial", "Intelligence", CY),
             ("code", "Software", "Development", VI)]
    b = f'    <text x="32" y="44" font-family="{MONO}" font-size="12" fill="{CY}" letter-spacing="2">PRIMARY INTERESTS</text>\n'
    b += f'    <text x="868" y="44" text-anchor="end" font-family="{MONO}" font-size="12" fill="#6E7681">areas I am learning · not expertise</text>\n'
    tw, gap, x0, y0 = 199, 13, 32, 62
    for i, (k, l1, l2, c) in enumerate(tiles):
        x = x0 + i * (tw + gap)
        b += f'    <rect x="{x}" y="{y0}" width="{tw}" height="132" rx="12" fill="#0D1117" fill-opacity="0.65" stroke="#30363D"/>\n'
        b += f'    <rect x="{x+20}" y="{y0}" width="36" height="2" fill="{c}"/>\n'
        b += "    " + glyph(k, x + 20, y0 + 22, c) + "\n"
        b += f'    <text x="{x+20}" y="{y0+92}" font-size="17" font-weight="700" fill="#E6EDF3">{l1}</text>\n'
        b += f'    <text x="{x+20}" y="{y0+114}" font-size="14" fill="#94A3B8">{l2}</text>\n'
    # additional exploration chips
    y = 232
    b += f'    <text x="32" y="{y+4}" font-family="{MONO}" font-size="12" fill="{VI}" letter-spacing="2">ALSO EXPLORING</text>\n'
    chips = ["Application Security", "Problem Solving", "Emerging Technologies", "Practical Project Development"]
    x, cy = 32, y + 20
    for i, t in enumerate(chips):
        cw = int(len(t) * 7.6) + 28
        c = CY if i % 2 == 0 else VI
        b += f'    <rect x="{x}" y="{cy}" width="{cw}" height="30" rx="15" fill="{c}" fill-opacity="0.08" stroke="{c}" stroke-opacity="0.45"/>\n'
        b += f'    <text x="{x+cw/2}" y="{cy+19.5}" text-anchor="middle" font-size="13.5" fill="#C9D1D9">{t}</text>\n'
        x += cw + 10
    desc = ("Primary interests: Python programming, cybersecurity, artificial intelligence, software development. "
            "Also exploring: application security, problem solving, emerging technologies, practical project development. "
            "Areas of learning, not expertise.")
    return frame(w, h + 2, "Technical interests", desc, b)


# ---- currently exploring panel ----
def learning():
    w = 900
    rows = [("base", "Programming fundamentals", "strengthening the core", CY),
            ("py", "Python development", "exploring the language", VI),
            ("shield", "Cybersecurity concepts", "learning how systems are secured", CY),
            ("ai", "AI applications", "understanding where AI is used", VI),
            ("puzzle", "Problem solving", "improving through practice", CY),
            ("build", "Practical software projects", "learning by building", VI)]
    b = f'    <text x="32" y="44" font-family="{MONO}" font-size="12" fill="{CY}" letter-spacing="2">LEARNING LOG</text>\n'
    b += f'    <text x="868" y="44" text-anchor="end" font-family="{MONO}" font-size="12" fill="#6E7681">no skill levels, just the work</text>\n'
    colw, rh, x0, y0 = 418, 78, 32, 64
    for i, (k, t, s, c) in enumerate(rows):
        col, row = i % 2, i // 2
        x, y = x0 + col * (colw + 0), y0 + row * rh
        b += "    " + glyph(k, x, y + 8, c).replace('stroke-width="2"', 'stroke-width="1.8"') + "\n"
        b += f'    <text x="{x+58}" y="{y+25}" font-size="16" font-weight="600" fill="#E6EDF3">{t}</text>\n'
        b += f'    <text x="{x+58}" y="{y+47}" font-family="{MONO}" font-size="12.5" fill="#94A3B8">{s}</text>\n'
    for row in (1, 2):
        yl = y0 + row * rh - 10
        b += f'    <rect x="32" y="{yl}" width="836" height="1" fill="#30363D" fill-opacity="0.7"/>\n'
    h = y0 + 3 * rh + 6
    desc = ("Currently exploring: strengthening programming fundamentals, exploring Python development, "
            "learning cybersecurity concepts, understanding AI applications, improving problem-solving, "
            "developing practical software projects.")
    return frame(w, h, "Currently exploring", desc, b)


def divider():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 12" width="900" height="12" role="img" aria-label="section divider">
  <defs><linearGradient id="l" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CY}" stop-opacity="0"/><stop offset="0.35" stop-color="{CY}" stop-opacity="0.55"/>
    <stop offset="0.65" stop-color="{VI}" stop-opacity="0.55"/><stop offset="1" stop-color="{VI}" stop-opacity="0"/></linearGradient></defs>
  <rect x="0" y="5.5" width="900" height="1" fill="url(#l)"/>
  <circle cx="450" cy="6" r="3" fill="#0D1117" stroke="{CY}" stroke-width="1.5"/>
</svg>
'''


for name, fn in [("interests.svg", interests), ("learning.svg", learning), ("divider.svg", divider)]:
    open(f"{OUT}/{name}", "w").write(fn())
print("ok")
