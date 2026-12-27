#!/usr/bin/env python3
"""Draws every card in the profile README as a self-contained animated SVG.

    python3 scripts/cards.py             redraw from data/profile.json
    python3 scripts/cards.py --refresh   recount from the GitHub API first

--refresh reads METRICS_TOKEN and METRICS_TOKEN_ORG. Both should be
fine-grained tokens that can only read: one for my account, one for my
organisation. The default Actions token only sees public repositories and would
undercount, so the last full count stays if a token is missing or expired.
The snake is also topped up every day from the public contribution calendar,
which needs only GITHUB_TOKEN. No third-party card server is involved, and no private repo name is written.
"""
import base64, collections, datetime as dt, html, json, math, os, pathlib, sys, textwrap
import urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data/profile.json", ROOT / "assets"
USER = "harudayoo"
API = os.environ.get("GITHUB_API_URL", "https://api.github.com")

# Lagoon, crab, booby, foam: the Galapagos palette shared with the portfolio.
LAGOON, REEF, LINE = "#06302f", "#0d4a47", "#2c6f69"
FOAM, MIST, CRAB, BOOBY, SAND = "#e6f4ee", "#a9cbc2", "#ff6a45", "#4cc3dc", "#f3c14b"
FONTS = "".join(
    f"@font-face{{font-family:{name};font-weight:{weight};src:url(data:font/woff2;base64,"
    f"{base64.b64encode((ROOT / 'scripts/fonts' / file).read_bytes()).decode()})}}"
    for name, weight, file in [("Anybody", "850", "anybody.woff2"), ("Hanken", "400 700", "hanken.woff2")])
esc = html.escape


# ── data ────────────────────────────────────────────────────────────────────
def api(path, token):
    req = urllib.request.Request(API + path, headers={
        "Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json",
        "User-Agent": "profile-cards"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def pages(path, token):
    n = 1
    while True:
        batch = api(f"{path}{'&' if '?' in path else '?'}per_page=100&page={n}", token)
        yield from batch
        if len(batch) < 100:
            return
        n += 1


def refresh(tokens):
    repos = {}
    for token in tokens:
        for r in pages("/user/repos?affiliation=owner,organization_member", token):
            if not r["fork"]:
                repos.setdefault(r["full_name"], []).append(token)
    days, langs, seen = collections.Counter(), collections.Counter(), set()
    for name, keys in repos.items():
        for token in keys:
            try:
                for c in pages(f"/repos/{name}/commits?author={USER}", token):
                    if c["sha"] not in seen:
                        seen.add(c["sha"])
                        days[c["commit"]["author"]["date"][:10]] += 1
                langs.update(api(f"/repos/{name}/languages", token))
                break
            except urllib.error.HTTPError as e:
                if e.code == 409:  # the repository is empty
                    break
                if e.code not in (403, 404):  # listed, but this token may not read it
                    raise
    if not days or not langs:
        raise ValueError("the API returned no commits or languages")
    return summarise(days, langs, len(repos))


def calendar(token):
    """What the public profile shows per day; includes private work only if the profile does."""
    q = ("query($u:String!){user(login:$u){contributionsCollection{restrictedContributionsCount contributionCalendar{"
         "weeks{contributionDays{date contributionCount}}}}}}")
    req = urllib.request.Request(os.environ.get("GITHUB_GRAPHQL_URL", API + "/graphql"),
                                 json.dumps({"query": q, "variables": {"u": USER}}).encode(),
                                 {"Authorization": f"Bearer {token}", "User-Agent": "profile-cards"})
    with urllib.request.urlopen(req, timeout=30) as r:
        got = json.load(r)["data"]["user"]["contributionsCollection"]
    cal = {x["date"]: x["contributionCount"] for w in got["contributionCalendar"]["weeks"] for x in w["contributionDays"]}
    print(f"::notice::The profile shows {sum(map(bool, cal.values()))} active days, and shares "
          f"{got['restrictedContributionsCount']} private contributions.")
    return cal


def streak(days):
    best = run = 0
    prev = None
    for d in sorted(map(dt.date.fromisoformat, days)):
        run = run + 1 if prev and (d - prev).days == 1 else 1
        best, prev = max(best, run), d
    return best


def top_up(d, cal):
    """Take the active days from the contribution calendar, which matches the graph on the profile.

    If the profile stops sharing private work, the calendar shrinks. Then the known
    days stay and only new ones are added.
    """
    to = max(d["days_to"], *cal)
    first = (dt.date.fromisoformat(to) - dt.timedelta(days=364)).isoformat()
    known = {k: n for k, n in d["days"].items() if k >= first}
    active = {k: n for k, n in cal.items() if n and k >= first}
    if len(active) < .9 * len(known):
        active = known | {k: max(n, known.get(k, 0)) for k, n in active.items() if k >= d["days_to"]}
    d.update(days_to=to, days=dict(sorted(active.items())), active_days_year=len(active),
             longest_streak=max(d["longest_streak"], streak(active)))


def summarise(days, langs, repos, today=None):
    today = today or dt.datetime.now(dt.timezone.utc).date()
    since = today - dt.timedelta(days=364)
    year = {d: n for d, n in days.items() if d >= since.isoformat()}
    weeks = [0] * 52
    for d, n in year.items():
        weeks[min((dt.date.fromisoformat(d) - since).days // 7, 51)] += n
    total = sum(langs.values()) or 1
    return {"as_of": today.isoformat(), "since": since.isoformat(), "repos": repos,
            "commits_total": sum(days.values()), "commits_year": sum(year.values()),
            "active_days_year": len(year), "longest_streak": streak(days), "weeks": weeks,
            "days_to": today.isoformat(), "days": dict(sorted(year.items())),
            "languages": [[k, round(v * 100 / total, 1)] for k, v in langs.most_common(7)]}


# ── drawing ─────────────────────────────────────────────────────────────────
def svg(w, h, label, body, css="", bg=LAGOON):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}"><title>{esc(label)}</title><style>{FONTS}'
            f'text{{font-family:Hanken,"Segoe UI",system-ui,sans-serif}}'
            f'.a{{font-family:Anybody,"Arial Black",sans-serif;font-weight:850}}{css}'
            f'@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.pk{{display:none}}}}'
            f'</style><rect width="{w}" height="{h}" fill="{bg}"/>{body}</svg>\n')


def t(x, y, s, size=14, fill=FOAM, weight=400, cls="", anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" class="{cls}" '
            f'text-anchor="{anchor}" fill="{fill}">{esc(str(s))}</text>')


def packet(path, color, dur, begin=0.0, r=3.2):
    return (f'<circle class="pk" r="{r}" fill="{color}"><animateMotion dur="{dur}s" begin="{begin}s" '
            f'repeatCount="indefinite" path="{path}"/></circle>')


def contour(cx, cy, r, wobble, seed):
    """One closed contour line of an island, as a smooth path."""
    pts = []
    for k in range(40):
        a = k / 40 * math.tau
        q = r * (1 + wobble * (math.sin(a * 3 + seed) + .6 * math.sin(a * 5 - seed * 2)))
        pts.append((cx + q * math.cos(a) * 1.35, cy + q * math.sin(a) * .8))
    mid = [((x + u) / 2, (y + v) / 2) for (x, y), (u, v) in zip(pts, pts[1:] + pts[:1])]
    d = f"M{mid[-1][0]:.1f} {mid[-1][1]:.1f}" + "".join(
        f"Q{x:.1f} {y:.1f} {u:.1f} {v:.1f}" for (x, y), (u, v) in zip(pts, mid))
    return d + "Z"


def hero():
    w, h = 1000, 340
    b = []
    fills = ["#0a3d3b", "#0f504c", "#17665f", CRAB, "#ff8a63", SAND]
    for i, r in enumerate([205, 165, 126, 88, 54, 24]):
        b.append(f'<path d="{contour(770, 176, r, .055, .8 + i * .12)}" fill="{fills[i]}" class="c" style="animation-delay:{-i*.9:.1f}s"/>')
    for i, r in enumerate([236, 268, 300]):
        b.append(f'<path d="{contour(770, 176, r, .05, .7 + i * .1)}" fill="none" stroke="{BOOBY}" stroke-opacity="{.5-i*.14:.2f}" '
                 f'stroke-width="1.5" class="c" style="animation-delay:{-i*1.3:.1f}s"/>')
    orbit = contour(770, 176, 236, .05, .7)
    b += [packet(orbit, FOAM, 14, 0, 5), packet(orbit, BOOBY, 14, -5, 4), packet(orbit, CRAB, 14, -9, 4)]
    for i, word in enumerate(["Harold", "Daniel", "Cayan"]):
        b.append(f'<g class="w" style="animation-delay:{i*.12:.2f}s">{t(40, 112 + i * 76, word, 88, FOAM, 850, "a")}</g>')
    b.append(t(42, 310, "AI engineer, full stack developer, founder. Davao City, Philippines.", 18, FOAM, 500))
    return svg(w, h, "Harold Daniel Cayan. AI engineer, full stack developer and founder.", "".join(b),
               "@keyframes c{50%{transform:scale(1.035)}}.c{transform-origin:770px 176px;animation:c 7s ease-in-out infinite}"
               "@keyframes w{from{transform:translateX(-60px) scaleX(.6);opacity:0}}.w{animation:w 1s cubic-bezier(.16,1,.3,1) both}")


PHASES = [
    ("Idea", ["product-analyst", "ux-researcher"], "a problem file"),
    ("Plan", ["system-architect", "data-architect", "api-designer", "ui-designer", "security-architect",
              "devops-planner", "red-team-critic"], "critique answered"),
    ("Test", ["test-designer", "a11y-perf-budgeter"], "a failing run"),
    ("Create", ["backend-engineer", "frontend-engineer", "db-engineer", "infra-engineer"], "that run, passing"),
    ("Verify", ["code-reviewer", "security-auditor", "qa-runner", "perf-a11y-auditor", "seo-auditor"], "reports on file"),
    ("Document", ["doc-writer", "memory-curator", "report-generator"], "maps rebuilt"),
]


def pipeline():
    w, h, cw, gap, nh = 1000, 560, 136, 28, 30
    mid, top = 300, 104
    b = [t(24, 50, "How a feature moves", 27, FOAM, 850, "a"),
         t(24, 76, "24 agents, six phases. A conductor routes the work; a gate checks the evidence.", 15, MIST)]
    cols = []
    for i, (_, agents, _) in enumerate(PHASES):
        x, y0 = 22 + i * (cw + gap), mid - (len(agents) * (nh + 4) - 4) / 2
        cols.append([(x, y0 + j * (nh + 4)) for j in range(len(agents))])
    for i in range(5):
        gx = cols[i][0][0] + cw + gap / 2
        for k, (x, y) in enumerate(cols[i]):
            p = f"M{x+cw} {y+nh/2:.1f}Q{gx} {y+nh/2:.1f} {gx} {mid}"
            b.append(f'<path d="{p}" fill="none" stroke="{LINE}" stroke-width="1.5"/>' + packet(p, CRAB, 2.6, round(i * .4 + k * .17, 2), 2.6))
        for k, (x, y) in enumerate(cols[i + 1]):
            p = f"M{gx} {mid}Q{gx} {y+nh/2:.1f} {x} {y+nh/2:.1f}"
            b.append(f'<path d="{p}" fill="none" stroke="{LINE}" stroke-width="1.5"/>' + packet(p, BOOBY, 2.6, round(.9 + i * .4 + k * .17, 2), 2.6))
        b.append(f'<rect x="{gx-8}" y="{mid-8}" width="16" height="16" transform="rotate(45 {gx} {mid})" fill="{SAND}"/>')
    for i, ((name, agents, proof), pts) in enumerate(zip(PHASES, cols)):
        x = pts[0][0]
        b.append(t(x, top + 34, name, 19, FOAM, 850, "a"))
        for a, (px, py) in zip(agents, pts):
            critic = a == "red-team-critic"
            b.append(f'<rect x="{px}" y="{py:.1f}" width="{cw}" height="{nh}" fill="{CRAB if critic else REEF}"/>'
                     + t(px + 9, round(py + 20, 1), a, 13.5, LAGOON if critic else FOAM, 700 if critic else 500))
        b.append(t(x, 452, "Closes on", 13, MIST) + t(x, 471, proof, 14.5, SAND, 700))
    a, c = 22 + 5 * (cw + gap) + 20, 22 + (cw + gap) + 20
    p = f"M{a} 486V522H{c}V486"
    b.append(f'<path d="{p}" fill="none" stroke="{BOOBY}" stroke-width="2"/>' + packet(p, FOAM, 6, 0, 5))
    b.append(f'<rect x="{(a+c)/2-196}" y="508" width="392" height="28" fill="{LAGOON}"/>'
             + t((a + c) / 2, 528, "Code graph and agent memory feed the next plan", 16, BOOBY, 700, "", "middle"))
    return svg(w, h, "IPTCVD agent graph: idea, plan, test, create, verify, document, with a gate between each phase "
               "and a feedback loop from documentation to planning.", "".join(b))


def stats(d):
    w, h = 490, 260
    b = [f'<rect width="{w}" height="150" fill="{CRAB}"/>', t(24, 88, f"{d['commits_total']:,}", 74, LAGOON, 850, "a"),
         t(26, 124, f"commits, {d['commits_year']:,} of them in the last 12 months", 17, LAGOON, 600)]
    for i, (n, l) in enumerate([(d["active_days_year"], "active days this year"), (d["longest_streak"], "days, longest streak"),
                                (d["repos"], "repositories")]):
        b.append(t(26 + i * 160, 200, n, 32, FOAM, 850, "a") + t(26 + i * 160, 226, l, 14, MIST))
    return svg(w, h, f"{d['commits_total']:,} commits, {d['commits_year']:,} in the last 12 months, {d['active_days_year']} active days, "
               f"longest streak {d['longest_streak']} days, {d['repos']} repositories.", "".join(b))


def languages(d):
    w, h = 490, 260
    rows, inks = d["languages"][:6], [CRAB, SAND, BOOBY, FOAM, "#7fae9f", LINE]
    b, x, total = [t(24, 46, "Languages", 24, FOAM, 850, "a")], 24.0, sum(p for _, p in rows)
    for i, ((n, p), c) in enumerate(zip(rows, inks)):
        bw = 442 * p / total
        b.append(f'<rect x="{x:.1f}" y="70" width="{bw:.1f}" height="56" fill="{c}" class="b" style="animation-delay:{i*.09:.2f}s"/>')
        cx, cy = 24 + (i % 2) * 226, 162 + (i // 2) * 30
        b.append(f'<rect x="{cx}" y="{cy-12}" width="14" height="14" fill="{c}"/>' + t(cx + 24, cy, n, 16, FOAM, 600)
                 + t(cx + 200, cy, f"{p}%", 16, MIST, 400, "", "end"))
        x += bw
    return svg(w, h, "Languages by code size: " + ", ".join(f"{n} {p}%" for n, p in rows), "".join(b),
               "@keyframes b{from{transform:scaleX(0)}}.b{transform-box:fill-box;transform-origin:left;animation:b .8s cubic-bezier(.16,1,.3,1) both}")


def activity(d):
    w, h, base = 1000, 240, 200
    top, since = max(d["weeks"]) or 1, dt.date.fromisoformat(d["since"])
    b = [t(24, 46, "Commits per week", 24, FOAM, 850, "a"),
         t(24, 70, f"Public and private work, counted {dt.date.fromisoformat(d['as_of']):%B %-d, %Y}", 14, MIST)]
    month_shown, peak_shown = None, False
    for i, n in enumerate(d["weeks"]):
        x, bh = 24 + i * 18.35, 128 * n / top
        if n:
            peak = n == top
            b.append(f'<rect x="{x:.1f}" y="{base-bh:.1f}" width="15" height="{bh:.1f}" fill="{CRAB if peak else BOOBY}" '
                     f'class="v" style="animation-delay:{i*.018:.2f}s"/>')
            if peak and not peak_shown:
                peak_shown = True
                b.append(t(round(x + 7.5, 1), round(base - bh - 9, 1), n, 17, CRAB, 700, "", "middle"))
        month = (since + dt.timedelta(days=i * 7)).strftime("%b")
        ahead = (since + dt.timedelta(days=i * 7 + 14)).strftime("%b")
        if month != month_shown and (i or month == ahead):  # skip a sliver of a first month
            month_shown = month
            b.append(t(round(x, 1), base + 23, month, 14, MIST))
    return svg(w, h, f"Commits per week over the last 12 months, peaking at {top}.", "".join(b),
               "@keyframes v{from{transform:scaleY(0)}}.v{transform-box:fill-box;transform-origin:bottom;animation:v .8s cubic-bezier(.16,1,.3,1) both}")


def snake(d):
    """The snake heads for the nearest active day and eats whatever it crosses."""
    w, h, size, pitch, ox, oy, body = 1000, 250, 14, 17.4, 40, 92, 5
    to = dt.date.fromisoformat(d["days_to"])
    first = to - dt.timedelta(days=364)
    sunday = first - dt.timedelta(days=(first.weekday() + 1) % 7)
    cells = {divmod((first + dt.timedelta(days=i) - sunday).days, 7): d["days"].get((first + dt.timedelta(days=i)).isoformat(), 0)
             for i in range(365)}
    ranked = sorted(n for n in cells.values() if n)
    cuts = [ranked[len(ranked) * q // 4] for q in (1, 2, 3)]
    inks = ["#17665f", BOOBY, SAND, FOAM]

    path, left, eaten = [(-1, 3)], {c for c, n in cells.items() if n}, {}
    while left:
        # breadth first, so each leg is the shortest way round its own body
        came, queue = {path[-1]: None}, collections.deque([path[-1]])
        blocked = set(path[-body:-1])
        while queue and queue[0] not in left:
            x, y = here = queue.popleft()
            for m in ((x + 1, y), (x, y + 1), (x, y - 1), (x - 1, y)):
                if m not in came and m not in blocked and -1 <= m[0] <= 53 and -1 <= m[1] <= 7:
                    came[m] = here
                    queue.append(m)
        leg, at = [], queue[0]
        while at != path[-1]:
            leg.append(at)
            at = came[at]
        path += reversed(leg)
        left.discard(path[-1])
        eaten[path[-1]] = len(path) - 1
    for _ in range(body + 2):  # leave by the right edge
        path.append((path[-1][0] + 1, path[-1][1]))
    while path[-1][0] < 60:
        path.append((path[-1][0] + 1, path[-1][1]))
    last, rest = len(path) - 1, 1.06  # the days grow back during the last few percent
    pct = lambda i: f"{100 * i / (last * rest):.2f}%"
    pos = lambda p: (round(ox + p[0] * pitch, 1), round(oy + p[1] * pitch, 1))

    turns = [i for i in range(last + 1) if i in (0, last) or
             (path[i][0] - path[i - 1][0], path[i][1] - path[i - 1][1]) != (path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1])]
    secs = round(last * rest * .085, 1)
    css = [f".d{{animation:{secs}s linear infinite}}.s{{animation:s {secs}s linear infinite backwards}}@keyframes s{{"
           + "".join("%s{transform:translate(%spx,%spx)}" % (pct(i), *pos(path[i])) for i in turns)
           + "100%%{transform:translate(%spx,%spx)}}" % pos(path[last])]
    b = [t(24, 46, "Contribution snake", 24, FOAM, 850, "a"),
         t(24, 70, f"It eats all {len(eaten)} of my active days this year, private work included", 14, MIST)]
    shown = None
    for (cx, cy), n in cells.items():
        x, y = pos((cx, cy))
        b.append(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" fill="{REEF}" fill-opacity=".55"/>')
        month = (sunday + dt.timedelta(days=cx * 7 + cy)).strftime("%b")
        if cy == 0 and month != shown:
            shown = month
            ahead = (sunday + dt.timedelta(days=cx * 7 + 14)).strftime("%b")
            if cx < 52 and (cx or month == ahead):  # skip a sliver of a first month
                b.append(t(x, oy + 7 * pitch + 14, month, 14, MIST))
        if n:
            i = eaten[(cx, cy)]
            css.append(f"@keyframes e{i}{{0%,{pct(i)}{{opacity:1}}{pct(i + .4)},97%{{opacity:0}}100%{{opacity:1}}}}")
            b.append(f'<rect class="d" style="animation-name:e{i}" x="{x}" y="{y}" width="{size}" height="{size}" '
                     f'fill="{inks[sum(n >= c for c in cuts)]}"/>')
    for k in reversed(range(body)):
        s = size - k * 1.4
        b.append(f'<rect class="s" style="animation-delay:{k * .085:.3f}s;transform:translate(-40px,-40px)" x="{(size - s) / 2:.1f}" y="{(size - s) / 2:.1f}" '
                 f'width="{s:.1f}" height="{s:.1f}" fill="{CRAB}"/>')
    return svg(w, h, f"A snake eating my {len(eaten)} active days of the last 12 months.", "".join(b), "".join(css))


PROJECTS = [
    ("iptcvd-pipeline", "IPTCVD", "Governed multi-agent delivery pipeline for Claude Code. Hooks decide when code may be written.",
     "Shell, agents, hooks, MCP", CRAB, LAGOON),
    ("galapagos-realty", "Realty platform", "Lots, buyers, billing, agents and payouts for realty companies. 13 modules, one auditable core. Private.",
     "Laravel 13, React 19, PostGIS", REEF, FOAM),
    ("phoniphaleia-vs", "Phoniphaleia", "Voting with homomorphic encryption, zero-knowledge proofs and secret sharing.",
     "Flask, Next.js, Circom, PostgreSQL", BOOBY, LAGOON),
    ("luna", "Luna", "HR in one place: time, leave, payroll and analytics, with passkeys and live updates.",
     "Laravel, React, Reverb, Anime.js", SAND, LAGOON),
    ("drmd-ect-system", "DRMD-ECT", "Cash-assistance payroll for disaster victims across the Davao Region.",
     "Laravel, Vue, MySQL", FOAM, LAGOON),
    ("paul-aws", "Paul-AWS", "Payroll for an air and water company, with PDF, Word and Excel exports.",
     "Laravel, Vue, Inertia", LAGOON, FOAM),
]


def project(i, name, desc, tech, bg, ink):
    w, h = 490, 200
    b = [f'<path d="{contour(440, 14, r, .06, i * 1.7)}" fill="none" stroke="{ink}" stroke-opacity=".28" stroke-width="1.5" '
         f'class="c" style="animation-delay:{-k*.8:.1f}s"/>' for k, r in enumerate([16, 32, 50])]
    b.append(t(24, 62, name, 34 if len(name) < 13 else 30, ink, 850, "a"))
    b += [t(25, 98 + k * 23, l, 17, ink, 500) for k, l in enumerate(textwrap.wrap(desc, 56))]
    b.append(t(25, 178, tech, 15, ink, 700))
    return svg(w, h, f"{name}: {desc}", "".join(b),
               "@keyframes c{50%{transform:scale(1.08)}}.c{transform-origin:440px 14px;animation:c 6s ease-in-out infinite}", bg)


def main():
    if "--refresh" in sys.argv:
        d = json.loads(DATA.read_text())
        tokens = [v for k in ("METRICS_TOKEN", "METRICS_TOKEN_ORG") if (v := os.environ.get(k))]
        if tokens:
            try:
                new = refresh(tokens)
                if new["commits_total"] < d["commits_total"]:
                    print("::warning::The tokens see fewer commits than the last count, so it is kept. "
                          "Check that both cover all repositories.")
                else:
                    d = new
                    print(f"::notice::Recounted {new['commits_total']} commits in {new['repos']} repositories.")
            except (urllib.error.HTTPError, ValueError) as e:
                print(f"::warning::The recount failed ({e}), so the last count is kept. A token may have expired.")
        else:
            print("::notice::No metrics token is set, so the last full count is kept.")
        if public := os.environ.get("GITHUB_TOKEN"):
            top_up(d, calendar(public))
        DATA.write_text(json.dumps(d, indent=1) + "\n")
    d = json.loads(DATA.read_text())
    OUT.mkdir(exist_ok=True)
    cards = {"hero": hero(), "pipeline": pipeline(), "stats": stats(d), "languages": languages(d), "activity": activity(d), "snake": snake(d)}
    for i, (slug, *rest) in enumerate(PROJECTS):
        cards[f"project-{slug}"] = project(i, *rest)
    for k, v in cards.items():
        (OUT / f"{k}.svg").write_text(v, encoding="utf-8")


if __name__ == "__main__":
    main()
