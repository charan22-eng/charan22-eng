"""Render profile graphics from GitHub's public calendar and public repository data."""
import json
import os
import re
from collections import Counter
from datetime import date, timedelta
from html import escape
from pathlib import Path
from urllib.request import Request, urlopen

USER = "charan22-eng"
OUT = Path(__file__).resolve().parents[1] / "assets"
MINT, GOLD, CORAL, WHITE, DIM = "#56efd3", "#ffc26c", "#ff8275", "#fff4dd", "#c1c8ef"
COLORS = [MINT, CORAL, GOLD, "#ac97ff", "#60baff", "#ef9ccc", "#a1abc8"]


def get(url):
    headers = {"User-Agent": "profile-artwork", "Accept-Language": "en"}
    if url.startswith("https://api.github.com/") and os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=25) as response:
        return response.read().decode()


def repositories():
    repos = []
    for page in range(1, 101):
        batch = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}&type=owner"))
        repos.extend(r for r in batch if not r["private"])
        if len(batch) < 100:
            break
    return repos


def calendar(html):
    # Weekday rows in the HTML are not chronological. Join tooltips by ID.
    tips = dict(re.findall(r'<tool-tip [^>]*for="([^"]+)"[^>]*>\s*([\d,]+|No) contributions? on ', html))
    days = {}
    for tag in re.findall(r'<td\s[^>]*data-date="[^"]+"[^>]*>', html):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
        n = tips[a["id"]]
        days[date.fromisoformat(a["data-date"])] = (0 if n == "No" else int(n.replace(",", "")), int(a["data-level"]))
    total = re.search(r'([\d,]+)\s+contributions?\s+in the last year', html)
    if len(days) < 365 or (max(days) - min(days)).days + 1 != len(days):
        raise ValueError("Incomplete public calendar")
    if total and sum(c for c, _ in days.values()) != int(total[1].replace(",", "")):
        raise ValueError("Calendar total mismatch")
    return dict(sorted(days.items()))


def streaks(counts):
    current = best = 0
    # Let the user contribute until the end of the current calendar day.
    for n in (counts if counts[-1] else counts[:-1]):
        current = current + 1 if n else 0
        best = max(best, current)
    return current, best


def svg(w, h, label, content, extra=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{escape(label)}</title>
<defs><linearGradient id="night" x2="1" y2="1">
<stop stop-color="#0d0e2b"/><stop offset=".65" stop-color="#1b1c46"/><stop offset="1" stop-color="#382451"/>
</linearGradient></defs>
<rect width="{w}" height="{h}" rx="16" fill="url(#night)"/>
{extra}
<g font-family="Segoe UI,Helvetica,Arial,sans-serif" fill="{WHITE}">
{content}
</g>
</svg>
'''


def text(x, y, value, size=18, color=WHITE, weight=500, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>\n'


def rect(x, y, w, h, fill, radius=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" rx="{radius}"/>\n'


def stats(repos, days, mobile):
    original = [r for r in repos if not r["fork"] and r["name"] != USER]
    langs = Counter(r["language"] for r in original if r["language"])
    parts = sorted(langs.items(), key=lambda item: (-item[1], item[0]))
    if len(parts) > 6:
        parts = parts[:5] + [("Other", sum(v for _, v in parts[5:]))]
    counts = [d[0] for d in days.values()]
    current, best = streaks(counts)
    stars = sum(r["stargazers_count"] for r in original)
    w = 420 if mobile else 860
    gap = 22 if mobile else 32
    end = max(days).strftime("%d %b %Y")
    s = text(gap, 36, "GitHub stats", 23, WHITE, 700) + text(w-gap, 35, end, 16, DIM, 500, "end")
    metrics = [(len(repos), "Public repos"), (stars, "Stars earned"), (f"{sum(counts):,}", "Contributions")]
    for i, (n, label) in enumerate(metrics):
        x = round(w * (i + .5) / 3) if mobile else 85 + i*134
        s += text(x, 91, n, 37, [MINT, GOLD, CORAL][i], 700, "middle")
        s += text(x, 117, label, 16, DIM, 500, "middle")
    y = 105 if mobile else 0
    x = gap if mobile else 476
    if mobile:
        s += rect(gap, 140, w-2*gap, 1, "#414169")
    else:
        s += rect(437, 54, 1, 68, "#484674")
    s += f'<g transform="translate({x+4} {y+60}) scale(3)"><path fill="{CORAL}" d="M6 0h3v3h2v2h2v4h2V7h2v4h1v6h-2v2h-2v2H4v-2H2v-2H0v-7h2V7h2v3h2V6h2V3H6Z"/><path fill="{GOLD}" d="M9 9h2v4h2v2h1v4h-2v2H6v-2H4v-4h2v-2h1v3h2Z"/></g>'
    s += text(x+78, y+77, f"{current} day" + ("" if current == 1 else "s"), 29, GOLD, 700)
    s += text(x+78, y+103, "Current streak", 17, DIM)
    s += text(x+228, y+77, f"{best} day" + ("" if best == 1 else "s"), 29, WHITE, 700)
    s += text(x+228, y+103, "Longest streak", 17, DIM)
    top = 237 if mobile else 148
    s += rect(gap, top, w-2*gap, 1, "#484674")
    s += text(gap, top+38, "Top languages", 22, WHITE, 700)
    s += text(w-gap, top+37, "By primary repo language", 15, DIM, 500, "end")
    left = gap
    for i, (name, n) in enumerate(parts):
        width = round(n * (w-2*gap)/sum(langs.values()))
        s += rect(left, top+56, max(2, width-3), 13, COLORS[i], 3)
        left += width
        cols = 2 if mobile else 3
        tx = gap + (i % cols) * ((w-2*gap)//cols)
        ty = top + 101 + (i//cols)*33
        s += rect(tx, ty-11, 11, 11, COLORS[i], 2)
        s += text(tx+21, ty, name, 17, WHITE, 600)
        s += text(tx+(160 if mobile else 218), ty, n, 17, DIM, 600, "end")
    h = top+96+33*((len(parts)+cols-1)//cols)
    label = f"{len(repos)} public repos, {stars} stars. Past year: {sum(counts)} contributions, streak {current} days, best {best} days. " + ", ".join(f"{k}: {v}" for k,v in parts)
    return svg(w, h, label, s)


def snake(days, animated):
    first = min(days) - timedelta(days=(min(days).weekday()+1)%7)
    cells = {((d-first).days//7, (d.weekday()+1)%7):level for d, (_,level) in days.items()}
    cols = max(x for x,y in cells)+1
    # Walk through occupied columns, visiting every active day exactly once.
    route = [(-i,3) for i in range(11, -1, -1)]
    for x in range(cols):
        ys = sorted(y for y in range(7) if cells.get((x,y)))
        if not ys:
            continue
        prev, row = route[-1]
        if abs(row-ys[-1]) < abs(row-ys[0]):
            ys.reverse()
        route.extend((i,row) for i in range(prev+1,x+1))
        for target in ys:
            while row != target:
                row += 1 if target > row else -1
                route.append((x,row))
    last, row = route[-1]
    route.extend((i,row) for i in range(last+1,cols+14))
    tick = .145
    duration = len(route)*tick
    start = 15
    w = cols*16+28
    s = '<g clip-path="url(#grid)">\n'
    styles = []
    for (x,y), level in sorted(cells.items()):
        color = ["#30325b","#2b7785","#31b9ae","#60efd2","#ffbd6b"][level]
        tile = rect(start+16*x, 16+16*y, 12, 12, color, 3)
        if level and animated:
            t = route.index((x,y))*100/len(route)
            styles.append(f'@keyframes c{x}_{y}{{0%,{t:.2f}%,100%{{fill:{color}}}{t+.12:.2f}%,95%{{fill:#30325b}}}}')
            tile = tile.replace('/>', f' style="animation:c{x}_{y} {duration:.3f}s linear -3.5s infinite"/>')
        s += tile
    palette = ["#ff847b","#ff9666","#ffac63","#ffc26c","#ffda81","#ffeda7","#fff4dc","#fff4dc"]
    for j, color in enumerate(palette):
        off = len(palette)-1-j
        points = route[-off:] + route[:-off] if off else route
        x,y = points[0]
        body = rect(0,0,14,14,color,4)
        if j == 7:
            body += rect(8,2,3,3,"#181433")+rect(8,9,3,3,"#181433")+rect(14,6,5,2,CORAL)
        if animated:
            moves = ";".join(f"{start-1+16*a} {15+16*b}" for a,b in points+[points[0]])
            body += f'<animateTransform attributeName="transform" type="translate" values="{moves}" begin="-3.5s" dur="{duration:.3f}s" calcMode="discrete" repeatCount="indefinite"/>'
        else:
            x = cols//2-4+j
            y = 3
        s += f'<g transform="translate({start-1+16*x} {15+16*y})">{body}</g>\n'
    s += '</g>'
    defs = f'<clipPath id="grid"><rect x="13" y="12" width="{w-26}" height="117"/></clipPath>'
    if styles:
        defs += "<style>"+"\n".join(styles)+"</style>"
    return svg(w, 140, "A pixel snake travels across the last year of GitHub contributions, Sunday to Saturday.", s, defs)


def render(repos, days):
    if not repos or not any(r["language"] for r in repos):
        raise ValueError("Missing repository data")
    for mobile in [False, True]:
        name = "activity-mobile.svg" if mobile else "activity.svg"
        (OUT/name).write_text(stats(repos, days, mobile), encoding="utf-8")
    for animated in [True, False]:
        name = "snake.svg" if animated else "snake-static.svg"
        (OUT/name).write_text(snake(days, animated), encoding="utf-8")
    print(max(days), len(repos), "public repositories,", sum(d[0] for d in days.values()), "contributions")


if __name__ == "__main__":
    render(repositories(), calendar(get(f"https://github.com/users/{USER}/contributions")))
