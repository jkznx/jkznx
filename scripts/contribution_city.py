#!/usr/bin/env python3
"""Render a GitHub contribution calendar as an isometric city skyline (SVG).

Usage:
  GITHUB_TOKEN=... python scripts/contribution_city.py --login jkznx --out assets/contribution-city.svg
  python scripts/contribution_city.py --from-json days.json --out assets/contribution-city.svg

days.json is a list of [date, count] pairs. Standard library only.
"""
import argparse
import datetime as dt
import json
import math
import os
import sys
import urllib.request

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

# Palette shared with the pixel room header.
BG_TOP, BG_BOTTOM = "#06080a", "#120c18"
GROUND = "#1a1422"
TEXT, MUTED = "#e9e7df", "#8f8a9c"
LIME, LAVENDER = (0xB7, 0xE7, 0x78), (0xAE, 0x75, 0xDA)

W, H = 1200, 460
WEEK = (19.0, 3.4)   # screen offset per week (x, y)
DAY = (-9.0, 7.6)    # screen offset per weekday
FOOT = 0.78          # building footprint as a share of the cell
MAX_H = 120.0


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "contribution-city"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors"):
        raise RuntimeError(payload["errors"])
    weeks = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]


TEAL = (0x5F, 0xD3, 0xC4)


def mix(a, b, t):
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def ramp(t):
    """Lavender for quiet days, through teal, to lime for the busiest."""
    return mix(LAVENDER, TEAL, t * 2) if t < 0.5 else mix(TEAL, LIME, t * 2 - 1)


def shade(rgb, k):
    return "#%02x%02x%02x" % tuple(max(0, min(255, round(c * k))) for c in rgb)


def pts(*ps):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in ps)


def streaks(counts):
    best = cur = 0
    for c in counts:
        cur = cur + 1 if c else 0
        best = max(best, cur)
    return best


def render(days):
    days = sorted((dt.date.fromisoformat(d), int(c)) for d, c in days)
    first = days[0][0]
    start = first - dt.timedelta(days=(first.weekday() + 1) % 7)  # Sunday-based weeks
    cells = []
    for d, c in days:
        idx = (d - start).days
        cells.append((idx // 7, idx % 7, d, c))
    n_weeks = max(w for w, *_ in cells) + 1
    peak = max((c for *_, c in cells), default=0) or 1
    total = sum(c for *_, c in cells)
    active = sum(1 for *_, c in cells if c)
    best_day = max(cells, key=lambda x: x[3])

    span_x = n_weeks * WEEK[0] + 7 * -DAY[0]
    ox = (W - span_x) / 2 + 7 * -DAY[0]
    oy = 190.0

    def base(w, d):
        return ox + w * WEEK[0] + d * DAY[0], oy + w * WEEK[1] + d * DAY[1]

    out = []
    a = (WEEK[0] * FOOT, WEEK[1] * FOOT)
    b = (DAY[0] * FOOT, DAY[1] * FOOT)
    tallest = None
    for w, d, date, c in sorted(cells, key=lambda x: (x[1], x[0])):
        x0, y0 = base(w, d)
        p0 = (x0, y0)
        p1 = (x0 + a[0], y0 + a[1])
        p2 = (x0 + a[0] + b[0], y0 + a[1] + b[1])
        p3 = (x0 + b[0], y0 + b[1])
        if c == 0:
            out.append(f'<polygon points="{pts(p0, p1, p2, p3)}" fill="{GROUND}" stroke="#241c2e" stroke-width=".6"/>')
            continue
        t = math.sqrt(c / peak)
        h = 6 + t * (MAX_H - 6)
        rgb = ramp(t)
        up = lambda p: (p[0], p[1] - h)
        out.append(
            f'<g><title>{date.isoformat()}: {c} contribution{"s" if c != 1 else ""}</title>'
            f'<polygon points="{pts(p3, p2, up(p2), up(p3))}" fill="{shade(rgb, .55)}"/>'
            f'<polygon points="{pts(p2, p1, up(p1), up(p2))}" fill="{shade(rgb, .38)}"/>'
            f'<polygon points="{pts(up(p0), up(p1), up(p2), up(p3))}" fill="{shade(rgb, 1.0)}"/>'
        )
        # lit windows on the front face of taller towers
        if h > 26:
            rows = int((h - 10) // 9)
            for r in range(rows):
                fy = 6 + r * 9
                for s in (0.3, 0.7):
                    wx = p3[0] + (p2[0] - p3[0]) * s
                    wy = p3[1] + (p2[1] - p3[1]) * s - h + fy
                    out.append(f'<rect x="{wx - 1.2:.1f}" y="{wy:.1f}" width="2.4" height="3" fill="#fff6c9" fill-opacity=".55"/>')
        out.append("</g>")
        if tallest is None or h > tallest[2]:
            tallest = (up(p0), up(p2), h)

    beacon = ""
    if tallest:
        (tx0, ty0), (tx2, ty2), _ = tallest
        bx, by = (tx0 + tx2) / 2, (ty0 + ty2) / 2
        beacon = (
            f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{bx:.1f}" y2="{by - 16:.1f}" stroke="{TEXT}" stroke-opacity=".6"/>'
            f'<circle cx="{bx:.1f}" cy="{by - 17:.1f}" r="2.6" fill="#ff5d73">'
            '<animate attributeName="opacity" values="1;.15;1" dur="1.6s" repeatCount="indefinite"/></circle>'
        )

    # month labels along the front edge
    labels = []
    seen = set()
    for w, d, date, c in cells:
        if d == 0 and date.day <= 7 and (date.year, date.month) not in seen:
            seen.add((date.year, date.month))
            x, y = base(w, 7)
            labels.append(f'<text x="{x + 4:.1f}" y="{y + 16:.1f}" class="m">{date.strftime("%b").lower()}</text>')

    stars = "".join(
        f'<circle cx="{(i * 137) % W}" cy="{18 + (i * 53) % 110}" r="{1 if i % 3 else 1.5}" fill="{TEXT}" opacity=".5">'
        f'<animate attributeName="opacity" values=".1;.7;.1" dur="{3 + i % 4}s" begin="{-(i % 5)}s" repeatCount="indefinite"/></circle>'
        for i in range(1, 26)
    )

    summary = (
        f"{total} contributions · {active} active days · longest streak {streaks([c for *_, c in cells])} days"
        f" · busiest {best_day[2].strftime('%b %d').lower()} ({best_day[3]})"
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">Contribution City</title>
<desc id="d">The last year of GitHub contributions for jkznx drawn as an isometric city: one building per day, taller for busier days. {summary}.</desc>
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BG_TOP}"/><stop offset="1" stop-color="{BG_BOTTOM}"/></linearGradient></defs>
<style>text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;fill:{TEXT}}}.m{{font-size:11px;fill:{MUTED}}}.s{{font-size:13px;fill:{MUTED}}}</style>
<rect width="{W}" height="{H}" rx="14" fill="url(#sky)"/>
{stars}
<text x="36" y="44" font-size="15" letter-spacing="3">CONTRIBUTION CITY</text>
<text x="36" y="{H - 24}" class="s">one tower per day · taller = more commits, issues, pull requests and reviews</text>
<g>{"".join(out)}</g>
{beacon}
{"".join(labels)}
<text x="{W - 36}" y="66" class="s" text-anchor="end">{summary}</text>
</svg>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--login", default="jkznx")
    ap.add_argument("--from-json")
    ap.add_argument("--out", default="assets/contribution-city.svg")
    args = ap.parse_args()
    if args.from_json:
        with open(args.from_json) as f:
            days = [(r[0], r[1]) for r in json.load(f)]
    else:
        token = os.environ.get("GITHUB_TOKEN")
        if not token:
            sys.exit("GITHUB_TOKEN is not set; keeping the existing SVG.")
        days = fetch(args.login, token)
    svg = render(days)
    with open(args.out, "w") as f:
        f.write(svg)
    print(f"wrote {args.out} ({len(days)} days)")


if __name__ == "__main__":
    main()
