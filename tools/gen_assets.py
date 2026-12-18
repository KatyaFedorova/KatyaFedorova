"""Generate the profile's custom SVG assets into ./assets."""

from pathlib import Path

OUT = Path(__file__).parent.parent / "assets"
OUT.mkdir(exist_ok=True)

PINK, PURPLE, BLUE, YELLOW, MINT = "#FF2E88", "#8B5CF6", "#3B82F6", "#FFC233", "#10D9A0"
BG, BG2 = "#0D0B1E", "#16122E"
SANS = "'Segoe UI', -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "'SF Mono', 'JetBrains Mono', Menlo, Consolas, monospace"


def defs(extra: str = "") -> str:
    return f"""<defs>
  <linearGradient id="brand" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{PINK}"/><stop offset=".5" stop-color="{PURPLE}"/><stop offset="1" stop-color="{BLUE}"/>
  </linearGradient>
  <linearGradient id="brandAnim" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{PINK}"><animate attributeName="stop-color" values="{PINK};{PURPLE};{BLUE};{PINK}" dur="6s" repeatCount="indefinite"/></stop>
    <stop offset="1" stop-color="{BLUE}"><animate attributeName="stop-color" values="{BLUE};{PINK};{PURPLE};{BLUE}" dur="6s" repeatCount="indefinite"/></stop>
  </linearGradient>
  <filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="b"/>
    <feFlood flood-color="{PURPLE}" flood-opacity=".7"/><feComposite in2="b" operator="in" result="halo"/>
    <feMerge><feMergeNode in="halo"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="blur" x="-150%" y="-150%" width="400%" height="400%"><feGaussianBlur stdDeviation="40"/></filter>
  {extra}
</defs>"""


def header() -> str:
    w, h = 1000, 300
    blobs = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".55" filter="url(#blur)">'
        f'<animate attributeName="cx" values="{x};{x+dx};{x}" dur="{d}s" repeatCount="indefinite"/>'
        f'<animate attributeName="cy" values="{y};{y+dy};{y}" dur="{d}s" repeatCount="indefinite"/></circle>'
        for x, y, r, c, dx, dy, d in [
            (120, 60, 140, PINK, 80, 40, 9), (480, 260, 150, PURPLE, -60, -50, 11),
            (860, 80, 150, BLUE, -90, 50, 10), (700, 280, 90, YELLOW, 60, -30, 8),
            (300, 300, 80, MINT, 50, -40, 12),
        ]
    )
    stars = "".join(
        f'<circle cx="{x}" cy="{y}" r="1.6" fill="#fff"><animate attributeName="opacity" values="0;1;0" dur="{d}s" begin="{b}s" repeatCount="indefinite"/></circle>'
        for x, y, d, b in [(80, 230, 3, 0), (260, 40, 4, 1), (420, 70, 3.5, .5), (610, 40, 5, 2), (760, 210, 3, 1.5),
                           (930, 250, 4, .2), (540, 250, 3.2, 2.4), (180, 150, 4.4, 1.1), (900, 160, 3.6, .8)]
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{defs(f'<clipPath id="clip"><rect width="{w}" height="{h}" rx="22"/></clipPath>')}
<rect width="{w}" height="{h}" rx="22" fill="{BG}"/>
<g clip-path="url(#clip)">{blobs}</g>
{stars}
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="21" fill="none" stroke="url(#brandAnim)" stroke-width="3"/>
<text x="500" y="128" text-anchor="middle" font-family="{SANS}" font-size="78" font-weight="800" fill="#fff" filter="url(#glow)" letter-spacing="-1">Kat Fedorova</text>
<text x="500" y="174" text-anchor="middle" font-family="{SANS}" font-size="24" font-weight="600" fill="#fff" opacity=".92">LLM Engineer  ·  AI Evaluation  ·  Quality</text>
<g transform="translate(250 205)">
  <rect width="500" height="48" rx="24" fill="#000" opacity=".55"/>
  <rect width="500" height="48" rx="24" fill="none" stroke="url(#brand)" stroke-width="2"/>
  <text x="26" y="31" font-family="{MONO}" font-size="18" fill="{MINT}">$</text>
  <text x="48" y="31" font-family="{MONO}" font-size="18" fill="#fff">eval run --model my-feature</text>
  <text x="395" y="31" font-family="{MONO}" font-size="18" font-weight="700" fill="{MINT}">PASS ✓
    <animate attributeName="opacity" values="0;0;1;1" keyTimes="0;.4;.45;1" dur="4s" repeatCount="indefinite"/></text>
  <rect x="378" y="14" width="10" height="20" fill="#fff">
    <animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>
</g>
</svg>"""


def stats() -> str:
    tiles = [
        ("7 yrs", "Software Developer in Test", "automation, CI/CD, quality gates", PINK),
        ("2 yrs", "AI Engineer", "LLM features and AI evaluation", PURPLE),
    ]
    w, h, gap = 1000, 170, 20
    tw = (w - gap * (len(tiles) - 1)) // len(tiles)
    parts = []
    for i, (big, label, sub, c) in enumerate(tiles):
        x = i * (tw + gap)
        parts.append(f"""<g transform="translate({x} 10)">
  <rect width="{tw}" height="150" rx="18" fill="{BG2}"/>
  <rect width="{tw}" height="150" rx="18" fill="none" stroke="{c}" stroke-width="2.5">
    <animate attributeName="stroke-opacity" values=".45;1;.45" dur="3s" begin="{i*.4}s" repeatCount="indefinite"/></rect>
  <rect x="20" y="18" width="36" height="5" rx="2.5" fill="{c}"/>
  <text x="20" y="80" font-family="{SANS}" font-size="50" font-weight="800" fill="{c}">{big}</text>
  <text x="20" y="110" font-family="{SANS}" font-size="17" font-weight="700" fill="#fff">{label}</text>
  <text x="20" y="133" font-family="{SANS}" font-size="15" fill="#B9B3D6">{sub}</text>
</g>""")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{defs()}
{''.join(parts)}
</svg>"""


def card(title: str, emoji: str, lines: list[str], tags: list[tuple[str, str]], accent: str, cta: str) -> str:
    w, h = 480, 230
    body = "".join(
        f'<text x="28" y="{100 + i*24}" font-family="{SANS}" font-size="16" fill="#D6D1EE">{t}</text>'
        for i, t in enumerate(lines)
    )
    x, chips = 28, []
    for label, c in tags:
        cw = 14 + len(label) * 8.2
        chips.append(f'<rect x="{x}" y="180" width="{cw}" height="28" rx="14" fill="{c}" fill-opacity=".18" stroke="{c}"/>'
                     f'<text x="{x+cw/2}" y="199" text-anchor="middle" font-family="{MONO}" font-size="13" font-weight="700" fill="{c}">{label}</text>')
        x += cw + 8
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{defs(f'<clipPath id="clip"><rect width="{w}" height="{h}" rx="20"/></clipPath>')}
<rect width="{w}" height="{h}" rx="20" fill="{BG}"/>
<circle cx="{w-40}" cy="30" r="90" fill="{accent}" opacity=".35" filter="url(#blur)" clip-path="url(#clip)"/>
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="19" fill="none" stroke="{accent}" stroke-width="2.5"/>
<text x="28" y="56" font-family="{SANS}" font-size="26" font-weight="800" fill="#fff">{emoji}  {title}</text>
<text x="{w-28}" y="199" text-anchor="end" font-family="{MONO}" font-size="14" font-weight="700" fill="{accent}">{cta} →</text>
{body}
{''.join(chips)}
</svg>"""


def divider() -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="24" viewBox="0 0 1000 24">
{defs()}
<rect x="0" y="10" width="1000" height="4" rx="2" fill="url(#brandAnim)" filter="url(#glow)"/>
</svg>"""


def footer() -> str:
    w, h = 1000, 150
    blobs = "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" opacity=".5" filter="url(#blur)">'
        f'<animate attributeName="cx" values="{x};{x+dx};{x}" dur="{d}s" repeatCount="indefinite"/></circle>'
        for x, y, r, c, dx, d in [(140, 120, 110, BLUE, 70, 10), (500, 20, 120, PURPLE, -60, 12),
                                  (860, 120, 110, PINK, -80, 9), (330, 150, 70, MINT, 50, 11), (700, 10, 70, YELLOW, 40, 8)]
    )
    stars = "".join(
        f'<circle cx="{x}" cy="{y}" r="1.5" fill="#fff"><animate attributeName="opacity" values="0;1;0" dur="{d}s" begin="{b}s" repeatCount="indefinite"/></circle>'
        for x, y, d, b in [(70, 40, 3, 0), (230, 110, 4, 1), (420, 30, 3.4, .6), (610, 120, 4.2, 1.8), (800, 35, 3, 1.2), (940, 100, 3.8, .3)]
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
{defs(f'<clipPath id="clip"><rect width="{w}" height="{h}" rx="22"/></clipPath>')}
<rect width="{w}" height="{h}" rx="22" fill="{BG}"/>
<g clip-path="url(#clip)">{blobs}</g>
{stars}
<rect x="1.5" y="1.5" width="{w-3}" height="{h-3}" rx="21" fill="none" stroke="url(#brandAnim)" stroke-width="3"/>
<text x="500" y="70" text-anchor="middle" font-family="{SANS}" font-size="34" font-weight="800" fill="#fff" filter="url(#glow)">Let's build something that passes its evals.</text>
<text x="500" y="108" text-anchor="middle" font-family="{MONO}" font-size="17" fill="{MINT}">katfedorova.com  ·  fedorovakatya1994@gmail.com</text>
</svg>"""


files = {
    "header.svg": header(),
    "stats.svg": stats(),
    "divider.svg": divider(),
    "footer.svg": footer(),
    "card-bie.svg": card("Business Idea Evaluator", "🔍",
                         ["An AI investor that stress-tests ideas,", "shipped with a full LLMOps stack:",
                          "25 graded evals, LLM judge, prompt gate."],
                         [("Langfuse", MINT), ("LLM-as-judge", PURPLE), ("FastAPI", BLUE)], PINK, "try it live"),
    "card-tomatopaws.svg": card("TomatoPaws", "🍅",
                                ["Pomodoro + guided fitness breaks on", "iOS, Android and web. LLM suggestions",
                                 "with an eval set and a CI quality gate."],
                                [("Kotlin MP", PINK), ("Claude", YELLOW), ("OpenAI", MINT)], PURPLE, "code"),
    "card-lasttrain.svg": card("LAST TRAIN", "🚇",
                               ["A Matrix-style logic game built on", "Raymond Smullyan's puzzles, made to",
                                "practise multi-agent coding."],
                               [("Game", MINT), ("Multi-agent", BLUE)], MINT, "play"),
}
for name, svg in files.items():
    (OUT / name).write_text(svg)
print("wrote", ", ".join(files))
