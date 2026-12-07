#!/usr/bin/env python3
"""Generates assets/activity.svg: a neon contribution matrix + top languages,
styled to match the profile README. Stdlib only.

Usage:  python scripts/update_activity.py [--out assets/activity.svg]
Env:    GH_USER   (default TheDarkKnight2508)
        GH_TOKEN  (optional, raises the REST API rate limit)
"""
import argparse, json, os, random, re, sys, urllib.request
from datetime import date, datetime, timedelta
from xml.sax.saxutils import escape as E

USER = os.environ.get("GH_USER") or os.environ.get("GITHUB_REPOSITORY_OWNER") or "TheDarkKnight2508"
TOKEN = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
EXCLUDE_LANGS = {"Jupyter Notebook"}          # notebooks skew byte counts
MONO = "'Courier New', Consolas, Menlo, 'DejaVu Sans Mono', monospace"
C, M, G, Y, P = "#00f0ff", "#ff2a6d", "#00ff41", "#f5d300", "#9d4dff"
LANG_COLORS = [C, M, G, Y, P, "#ff8a00"]
LEVELS = ["#150c2b", "#0a5c36", "#00a844", "#00ff41", "#b8ffd0"]


def get(url, accept=None):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (profile-activity-bot)"})
    if accept: req.add_header("Accept", accept)
    if TOKEN and "api.github.com" in url: req.add_header("Authorization", f"Bearer {TOKEN}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


# ---------- contributions (public calendar HTML, no auth needed) ----------
def fetch_contributions():
    h = get(f"https://github.com/users/{USER}/contributions")
    cells = re.findall(r'data-date="(\d{4}-\d{2}-\d{2})"\s+id="([^"]+)"\s+data-level="(\d)"', h)
    tips = {i: t for i, t in re.findall(r'for="([^"]+)"[^>]*>\s*([^<]*?)\s*</tool-tip>', h)}
    days = []
    for d, cid, lvl in cells:
        m = re.match(r"(\d+) contribution", tips.get(cid, ""))
        days.append((datetime.strptime(d, "%Y-%m-%d").date(), int(lvl), int(m.group(1)) if m else 0))
    days.sort()
    if not days: raise SystemExit("could not parse contribution calendar")
    return days


# ---------- languages (public, non-fork repos) ----------
def fetch_languages():
    totals = {}
    try:
        repos = json.loads(get(f"https://api.github.com/users/{USER}/repos?per_page=100&type=owner"))
        for r in repos:
            if r.get("fork"): continue
            try:
                langs = json.loads(get(r["languages_url"]))
            except Exception:
                langs = {r["language"]: 1} if r.get("language") else {}
            for k, v in langs.items():
                if k not in EXCLUDE_LANGS: totals[k] = totals.get(k, 0) + v
    except Exception as e:
        print("language fetch failed:", e, file=sys.stderr)
        fb = os.environ.get("FALLBACK_LANGS")
        if fb: totals = json.loads(fb)
    return sorted(totals.items(), key=lambda kv: -kv[1])


def streaks(days):
    best = cur = run = 0
    for _, _, n in days:
        run = run + 1 if n > 0 else 0
        best = max(best, run)
    i = len(days) - 1
    if days[i][2] == 0: i -= 1          # today may not have commits yet
    while i >= 0 and days[i][2] > 0:
        cur += 1; i -= 1
    return cur, best


def build(days, langs):
    random.seed(2508)
    W, H = 1000, 392
    pitch, cs = 17, 14
    x0, y0 = 72, 100
    total = sum(n for _, _, n in days)
    cur, best = streaks(days)
    top = max(days, key=lambda t: t[2])
    first = days[0][0]
    start = first - timedelta(days=(first.weekday() + 1) % 7)   # Sunday on/before first day
    cols = (days[-1][0] - start).days // 7 + 1
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="GitHub contribution matrix and top languages">']
    s.append(f'''<defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity="0.30"/></pattern>
<linearGradient id="sweepg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{C}" stop-opacity="0"/><stop offset="1" stop-color="{C}" stop-opacity="0.35"/></linearGradient>
<clipPath id="heat"><rect x="{x0-4}" y="{y0-4}" width="{cols*pitch+8}" height="{7*pitch+8}"/></clipPath>
<style>.tw{{animation:tw 3s ease-in-out infinite alternate}}@keyframes tw{{from{{opacity:.55}}to{{opacity:1}}}}
.sweep{{animation:sw 7s linear infinite}}@keyframes sw{{from{{transform:translateX(-60px)}}to{{transform:translateX({cols*pitch+20}px)}}}}
.bar{{transform-box:fill-box;transform-origin:left;animation:grow 1.6s ease-out both}}@keyframes grow{{from{{transform:scaleX(0)}}to{{transform:scaleX(1)}}}}
.blink{{animation:b 1s infinite steps(1)}}@keyframes b{{0%,49%{{opacity:1}}50%,100%{{opacity:0}}}}</style></defs>''')
    s.append(f'<rect width="{W}" height="{H}" fill="#05010d"/>')
    c = 18
    s.append(f'<polygon points="{4+c},4 {W-4},4 {W-4},{H-4-c} {W-4-c},{H-4} 4,{H-4} 4,{4+c}" fill="none" stroke="{C}" stroke-width="2"/>')
    # title
    s.append(f'<text x="28" y="40" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="3" fill="{C}" filter="url(#glow)">CONTRIBUTION MATRIX</text>')
    s.append(f'<text x="{W-28}" y="40" text-anchor="end" font-family="{MONO}" font-size="14" fill="{M}">{total} contributions // last 365 days<tspan class="blink" fill="{G}"> █</tspan></text>')
    s.append(f'<line x1="28" y1="52" x2="{W-28}" y2="52" stroke="{C}" stroke-opacity="0.35"/>')
    # months
    last = None
    for ci in range(cols):
        d = start + timedelta(days=ci * 7)
        if d < first: d = first
        if d.month != last and (ci == 0 or d.day <= 7):
            if ci <= cols - 2 or True:
                s.append(f'<text x="{x0+ci*pitch}" y="{y0-12}" font-family="{MONO}" font-size="11" fill="#8f86b8">{d.strftime("%b").upper()}</text>')
            last = d.month
    for r, lab in ((1, "MON"), (3, "WED"), (5, "FRI")):
        s.append(f'<text x="28" y="{y0+r*pitch+11}" font-family="{MONO}" font-size="10" fill="#8f86b8">{lab}</text>')
    # cells
    s.append('<g clip-path="url(#heat)">')
    for d, lvl, n in days:
        ci = (d - start).days // 7
        ri = (d.weekday() + 1) % 7
        x, y = x0 + ci * pitch, y0 + ri * pitch
        extra = ""
        if lvl >= 3:
            extra = f' class="tw" style="animation-delay:{random.uniform(0,3):.1f}s" filter="url(#glow)"'
        stroke = f' stroke="{M}" stroke-width="1.5"' if d == days[-1][0] else ""
        s.append(f'<rect x="{x}" y="{y}" width="{cs}" height="{cs}" rx="2" fill="{LEVELS[lvl]}"{stroke}{extra}><title>{n} contributions on {d.isoformat()}</title></rect>')
    s.append(f'<rect class="sweep" x="{x0}" y="{y0-4}" width="60" height="{7*pitch+8}" fill="url(#sweepg)"/>')
    s.append('</g>')
    # legend
    lx = x0 + cols * pitch - 5 * 22 - 70
    ly = y0 + 7 * pitch + 22
    s.append(f'<text x="{lx}" y="{ly+11}" text-anchor="end" font-family="{MONO}" font-size="11" fill="#8f86b8">LESS</text>')
    for i, col in enumerate(LEVELS):
        s.append(f'<rect x="{lx+10+i*18}" y="{ly}" width="14" height="14" rx="2" fill="{col}"/>')
    s.append(f'<text x="{lx+10+5*18+4}" y="{ly+11}" font-family="{MONO}" font-size="11" fill="#8f86b8">MORE</text>')
    # stat tiles
    tiles = [("TOTAL", str(total), C), ("CURRENT STREAK", f"{cur}d", G), ("LONGEST STREAK", f"{best}d", Y), ("BEST DAY", f"{top[2]}", M)]
    for i, (lab, val, col) in enumerate(tiles):
        tx = 28 + i * 140
        s.append(f'<text x="{tx}" y="{ly+12}" font-family="{MONO}" font-size="24" font-weight="700" fill="{col}" filter="url(#glow)">{val}</text>')
        s.append(f'<text x="{tx}" y="{ly+30}" font-family="{MONO}" font-size="10" letter-spacing="1" fill="#8f86b8">{lab}</text>')
    # languages
    ty = 292
    s.append(f'<line x1="28" y1="{ty-20}" x2="{W-28}" y2="{ty-20}" stroke="{M}" stroke-opacity="0.35"/>')
    s.append(f'<text x="28" y="{ty}" font-family="{MONO}" font-size="15" font-weight="700" letter-spacing="3" fill="{M}" filter="url(#glow)">TOP LANGUAGES</text>')
    s.append(f'<text x="{W-28}" y="{ty}" text-anchor="end" font-family="{MONO}" font-size="11" fill="#8f86b8">public repos // by code size</text>')
    tot = sum(v for _, v in langs)
    if tot:
        bx, bw, by = 28, W - 56, ty + 16
        pos = bx
        for i, (name, v) in enumerate(langs[:6]):
            w = max(bw * v / tot, 3)
            s.append(f'<rect class="bar" x="{pos:.1f}" y="{by}" width="{w-2:.1f}" height="14" fill="{LANG_COLORS[i%len(LANG_COLORS)]}" style="animation-delay:{i*0.2:.1f}s"/>')
            pos += w
        for i, (name, v) in enumerate(langs[:6]):
            lx2 = 28 + i * 158
            col = LANG_COLORS[i % len(LANG_COLORS)]
            s.append(f'<rect x="{lx2}" y="{by+32}" width="10" height="10" fill="{col}"/>')
            s.append(f'<text x="{lx2+18}" y="{by+41}" font-family="{MONO}" font-size="13" fill="#e6e1ff">{E(name)} <tspan fill="{col}">{100*v/tot:.1f}%</tspan></text>')
    else:
        s.append(f'<text x="28" y="{ty+34}" font-family="{MONO}" font-size="13" fill="#8f86b8">no public language data yet. push some repos!</text>')
    s.append(f'<text x="{W-28}" y="{H-14}" text-anchor="end" font-family="{MONO}" font-size="10" fill="#5d5580">auto-updated {date.today().isoformat()} // @{E(USER)}</text>')
    s.append(f'<rect width="{W}" height="{H}" fill="url(#scan)" opacity="0.5"/>')
    s.append('</svg>')
    return "\n".join(s)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("--out", default="assets/activity.svg")
    a = ap.parse_args()
    svg = build(fetch_contributions(), fetch_languages())
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w", encoding="utf-8").write(svg)
    print("wrote", a.out)
