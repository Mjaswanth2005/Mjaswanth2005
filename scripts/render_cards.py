#!/usr/bin/env python3
"""Draw the profile README cards as animated SVGs in cards/ (stdlib only).

Edit the CONTENT block to change what the profile says.
GitHub shows these through <img>, so: CSS animation only, fonts embedded.
"""
import base64
import datetime as dt
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "cards"

# ---------------------------- CONTENT ----------------------------------------
EYEBROW = "FINAL-YEAR ENGINEERING STUDENT · SRM KTR"
NAME = ("M.", "Jaswanth")
INTRO = ["I build AI tools and full-stack apps,", "and I learn by shipping them."]
FOOT = "github.com/Mjaswanth2005"
TILES = [  # file, label, big, italic word, blurb lines
    ("build", "SYSTEMS", "C++17", "solver",
     ["Thermal FEA, multicore benchmarks", "and backprop, built in native C++."]),
    ("data", "DATA", "163", "flipped",
     ["Tamil Nadu 2021 vs 2026: 163 of", "234 seats changed winning party."]),
    ("learn", "SEARCH", "Fashion", "search",
     ["Finds 'red tie, white shirt', not the", "colours swapped, via OWL-ViT + CLIP."]),
]
REPOS = [  # repo, title, description lines, language
    ("twiggy-genie", "Twiggy Genie",
     ["Order food from any AI assistant", "over MCP, with safety rules in code."], "Next.js + MCP"),
    ("standoff", "Standoff",
     ["A voice-first game for practising", "a better price, rent or salary."], "Python + Next.js"),
    ("Belief-Ledger", "Belief Ledger",
     ["Tracks what you believe, why you", "believe it, and how it changes."], "FastAPI + React"),
]

# ---------------------------- STYLE (colours from the reference profile) -----
PAPER, INK, SOFT, MUTED, LINE = "#f3f3f1", "#111111", "#3a3a3c", "#6e6e73", "#dcdcd7"
BLUE, RED, YELLOW, PARTIAL = "#2f55ff", "#ef3b2d", "#ffc81a", "#c9c9c4"
LEVELS = ["#e2e2de", "#c8d3ff", "#94a8ff", BLUE, "#1a3be0"]
W, THIRD = 880, 880 / 3
SERIF, SANS, MONO = "'S',Georgia,serif", "'G',system-ui,sans-serif", "'M',monospace"
FONTS = {"serif": ("S", "normal", 400), "serif-italic": ("S", "italic", 400),
         "sans": ("G", "normal", 400), "sans-bold": ("G", "normal", 600),
         "mono": ("M", "normal", 400)}
CSS = """
@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes grow{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes drop{0%{opacity:0;transform:translateY(60px) scale(.8)}70%{opacity:1;transform:translateY(-6px) scale(1.02)}100%{opacity:1;transform:none}}
@keyframes blink{50%{opacity:.25}}
@keyframes nudge{50%{transform:translateX(5px)}}
@keyframes sweep{0%{transform:translateX(-200px)}25%,100%{transform:translateX(460px)}}
.rise{animation:rise .8s ease-out both}
.fade{animation:fade .6s ease-out both}
.grow{transform-box:fill-box;transform-origin:bottom;animation:grow .8s ease-out both}
.drop{animation:drop 1s ease-out both}
.blink{animation:blink 1.6s infinite}
.nudge{animation:nudge 1.8s ease-in-out infinite}
.sweep{animation:sweep 5s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.sweep{display:none}}
"""


def face(key):
    family, style, weight = FONTS[key]
    data = base64.b64encode((ROOT / "fonts" / f"{key}.woff").read_bytes()).decode()
    return (f"@font-face{{font-family:'{family}';font-style:{style};font-weight:{weight};"
            f"src:url(data:font/woff;base64,{data}) format('woff')}}")


def save(name, w, h, body, label, left=0, right=0, bottom=12, fonts=tuple(FONTS)):
    """Padding is baked into each SVG so rows tile evenly on GitHub."""
    tw, th = w + left + right, h + bottom
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{tw:.2f}" height="{th}" '
           f'viewBox="0 0 {tw:.2f} {th}" role="img" aria-label="{escape(label)}">'
           f'<style>{"".join(face(f) for f in fonts)}{CSS}</style>'
           f'<g transform="translate({left:.2f} 0)">{body}</g></svg>')
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")


def text(x, y, s, size, fill, font=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" '
            f'fill="{fill}" {extra}>{escape(s)}</text>')


def anim(cls, delay, body):
    return f'<g class="{cls}" style="animation-delay:{delay:.2f}s">{body}</g>'


def box(w, h, fill=PAPER):
    return f'<rect width="{w:.2f}" height="{h}" rx="14" fill="{fill}"/>'


def hero():
    rows = (ROOT / "data" / "portrait.txt").read_text().rstrip("\n").split("\n")
    art = "".join(anim("fade", 0.25 + i * 0.025, text(
        470, 44 + i * 5.9, row, 6.4, INK, "monospace",
        'xml:space="preserve" textLength="370" lengthAdjust="spacing"'))
        for i, row in enumerate(rows))
    body = box(W, 420)
    body += (f'<defs><linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="0" x2="600" y1="0" y2="0">'
             f'<stop offset=".42" stop-color="{INK}"/><stop offset=".5" stop-color="{BLUE}"/>'
             f'<stop offset=".58" stop-color="{INK}"/><animateTransform attributeName="gradientTransform" '
             f'type="translate" values="-600 0;600 0;600 0" keyTimes="0;.45;1" dur="7s" begin="1.6s" '
             f'repeatCount="indefinite"/></linearGradient></defs>')
    body += f'<rect class="blink" x="48" y="49" width="8" height="8" rx="2" fill="{BLUE}"/>'
    body += anim("fade", 0, text(66, 57, EYEBROW, 12, MUTED, MONO, 'letter-spacing="1"'))
    body += anim("rise", .15, text(44, 180, NAME[0], 112, INK, SERIF))
    body += anim("rise", .3, text(44, 280, NAME[1], 112, "url(#shine)", SERIF, 'font-style="italic"'))
    body += anim("rise", .55, "".join(text(48, 330 + i * 27, s, 18, SOFT) for i, s in enumerate(INTRO)))
    body += anim("fade", .8, text(48, 394, FOOT, 13, INK, MONO))
    save("hero", W, 420, body + art, f"{' '.join(NAME)}. {EYEBROW}. {' '.join(INTRO)}")


def heatmap(days):
    lead = (dt.date.fromisoformat(days[0]["date"]).weekday() + 1) % 7
    cols = (len(days) + lead + 6) // 7
    step, gy = 15, 96
    gx = (W - (cols * step - 3)) / 2
    cells, months, last = "", "", None
    for i, day in enumerate(days):
        col, row = divmod(i + lead, 7)
        date = dt.date.fromisoformat(day["date"])
        if row == 0 and date.month != last:
            if date.day <= 7 and col < cols - 2:
                months += text(gx + col * step, gy + 121, date.strftime("%b"), 11, MUTED, MONO)
            last = date.month
        cells += (f'<rect class="fade" style="animation-delay:{.4 + col * .03 + row * .02:.2f}s" '
                  f'x="{gx + col * step:.1f}" y="{gy + row * step}" width="12" height="12" rx="3" '
                  f'fill="{LEVELS[min(day["level"], 4)]}"/>')
    body = box(W, 250) + anim("rise", .2, f'<text x="{gx}" y="62" font-family="{SERIF}" font-size="34" '
                              f'fill="{INK}">Day by day, <tspan font-style="italic" fill="{BLUE}">in blue</tspan></text>')
    body += text(W - gx, 60, "REFRESHED DAILY", 12, MUTED, MONO, 'text-anchor="end" letter-spacing="1"')
    save("heatmap", W, 250, body + cells + months, "Contribution graph for the last year")


def streaks(days):
    best = run = 0
    for d in days:
        run = run + 1 if d["count"] else 0
        best = max(best, run)
    return best


def activity(data):
    days = data["days"]
    monthly = {}
    for d in days:
        monthly[d["date"][:7]] = monthly.get(d["date"][:7], 0) + d["count"]
    months = sorted(monthly.items())[-12:]
    top = max(v for _, v in months) or 1
    body = box(W, 340) + text(40, 58, "THE LAST 12 MONTHS ON GITHUB", 12, MUTED, MONO, 'letter-spacing="1"')
    body += anim("rise", .2, f'<text x="38" y="114" font-family="{SERIF}" font-size="52" fill="{INK}">'
                 f'{data["total_contributions"]:,} <tspan font-style="italic">contributions</tspan></text>')
    for i, (month, total) in enumerate(months):
        x, h = 40 + i * 47.5, max(4, round(total / top * 130))
        fill = BLUE if total == top and total else PARTIAL if i == len(months) - 1 else INK
        body += (f'<rect class="grow" style="animation-delay:{.4 + i * .07:.2f}s" x="{x}" y="{292 - h}" '
                 f'width="37" height="{h}" rx="4" fill="{fill}"/>')
        body += text(x + 18.5, 314, dt.date.fromisoformat(month + "-01").strftime("%b"), 11, MUTED,
                     MONO, 'text-anchor="middle"')
        if total:
            body += text(x + 18.5, 284 - h, str(total), 11, BLUE if total == top else MUTED,
                         MONO, 'text-anchor="middle"')
    stats = [(f'{streaks(days)} days', "longest streak"),
             (f'{data["active_days"]} days', "with a contribution"),
             (f'{data["best_day"]["count"]}', "on the busiest day")]
    for i, (big, small) in enumerate(stats):
        y = 104 + i * 92
        body += anim("rise", .9 + i * .15, text(650, y, big, 40, INK, SERIF) + text(650, y + 24, small, 13, MUTED))
        if i < 2:
            body += f'<rect x="650" y="{y + 44}" width="190" height="1" fill="{LINE}"/>'
    save("activity", W, 340, body, f'{data["total_contributions"]} contributions in the last year')


def tiles():
    colors = [(BLUE, "#ffffff"), (RED, "#ffffff"), (YELLOW, INK)]
    w = THIRD - 8
    for i, ((name, label, big, word, blurb), (bg, fg)) in enumerate(zip(TILES, colors)):
        body = f'<defs><clipPath id="c">{box(w, 210)}</clipPath></defs><g clip-path="url(#c)">'
        body += box(w, 210, bg)
        body += (f'<path class="sweep" style="animation-delay:{1.4 + i * .3:.1f}s" d="M0 0h50L0 210h-50z" '
                 f'fill="#fff" opacity=".13"/></g>')
        body += text(24, 38, label, 12, fg, MONO, 'letter-spacing="1.2"')
        body += f'<g class="nudge">{text(250, 38, "→", 14, fg, "monospace")}</g>'
        body += (f'<text x="22" y="112" font-family="{SERIF}" font-size="46" fill="{fg}">{escape(big)} '
                 f'<tspan font-style="italic">{escape(word)}</tspan></text>')
        body += "".join(text(24, 152 + j * 20, s, 12.5, fg) for j, s in enumerate(blurb))
        save(name, w, 210, anim("drop", .2 + i * .2, body), f"{label}: {big} {word}", 4 * i, 8 - 4 * i)


def repos():
    w = THIRD - 8
    for i, ((repo, title, desc, lang), color) in enumerate(zip(REPOS, [BLUE, RED, YELLOW])):
        body = box(w, 176) + f'<rect x="24" y="30" width="8" height="8" rx="2" fill="{color}"/>'
        body += text(40, 39, title, 18, INK, SANS, 'font-weight="600"')
        body += "".join(text(24, 74 + j * 21, s, 13, SOFT) for j, s in enumerate(desc))
        body += text(24, 152, lang, 12, MUTED, MONO)
        save(f"repo-{i + 1}", w, 176, anim("rise", .3 + i * .12, body), f"{title}: {' '.join(desc)}",
             4 * i, 8 - 4 * i)


def titles():
    for theme, fill in (("light", INK), ("dark", "#e6edf3")):
        body = (f'<text x="2" y="46" font-family="{SERIF}" font-size="34" fill="{fill}">What I\'m '
                f'<tspan font-style="italic">coding</tspan></text>')
        save(f"title-{theme}", W, 64, anim("rise", .2, body), "What I'm coding", bottom=0,
             fonts=("serif", "serif-italic"))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    contributions = json.loads((ROOT / "data" / "contributions.json").read_text())
    hero()
    heatmap(contributions["days"])
    activity(contributions)
    tiles()
    titles()
    repos()
    print("cards written")
