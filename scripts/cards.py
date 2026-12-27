#!/usr/bin/env python3
"""Draws every card in the profile README as a self-contained animated SVG.

    python3 scripts/cards.py             redraw from data/profile.json
    python3 scripts/cards.py --refresh   recount from the GitHub API first

--refresh needs METRICS_TOKEN: a token that can read private and organisation
repositories. The default Actions token only sees public ones and would
undercount, so without METRICS_TOKEN the last full count is kept.
No third-party card server is involved, and no private repo name is written.
"""
import collections, datetime as dt, html, json, os, pathlib, sys, textwrap
import urllib.error, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data/profile.json", ROOT / "assets"
USER = "harudayoo"
API = os.environ.get("GITHUB_API_URL", "https://api.github.com")

BG, PANEL, LINE = "#0a0a0a", "#10151d", "#243040"
TEXT, MUTED, BLUE, DEEP = "#f5f5f5", "#a0a8b4", "#4d9fff", "#0066ff"
GREEN, AMBER, RED, VIOLET = "#3ddc97", "#ffb454", "#ff6b7a", "#b794ff"
SANS = "'Space Grotesk','Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANG = {"PHP": "#8892d6", "JavaScript": "#f7df1e", "TypeScript": "#3178c6", "Python": "#4b8bbe",
        "Shell": "#89e051", "Vue": "#41b883", "CSS": "#a06cd5", "HTML": "#e34c26", "Blade": "#f7523f",
        "C++": "#f34b7d", "Kotlin": "#a97bff", "Dart": "#00b4ab", "Swift": "#f05138"}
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


def refresh(token):
    repos = [r for r in pages("/user/repos?affiliation=owner,organization_member", token) if not r["fork"]]
    days, langs, seen = collections.Counter(), collections.Counter(), set()
    for r in repos:
        name = r["full_name"]
        try:
            for c in pages(f"/repos/{name}/commits?author={USER}", token):
                if c["sha"] not in seen:
                    seen.add(c["sha"])
                    days[c["commit"]["author"]["date"][:10]] += 1
        except urllib.error.HTTPError as e:
            if e.code != 409:  # 409: the repository is empty
                raise
            continue
        langs.update(api(f"/repos/{name}/languages", token))
    if not days or not langs:
        sys.exit("The API returned no commits or languages; keeping the last count.")
    return summarise(days, langs, len(repos))


def summarise(days, langs, repos, today=None):
    today = today or dt.datetime.now(dt.timezone.utc).date()
    since = today - dt.timedelta(days=364)
    year = {d: n for d, n in days.items() if d >= since.isoformat()}
    best = run = 0
    prev = None
    for d in sorted(map(dt.date.fromisoformat, days)):
        run = run + 1 if prev and (d - prev).days == 1 else 1
        best, prev = max(best, run), d
    weeks = [0] * 52
    for d, n in year.items():
        weeks[min((dt.date.fromisoformat(d) - since).days // 7, 51)] += n
    total = sum(langs.values()) or 1
    return {"as_of": today.isoformat(), "since": since.isoformat(), "repos": repos,
            "commits_total": sum(days.values()), "commits_year": sum(year.values()),
            "active_days_year": len(year), "longest_streak": best, "weeks": weeks,
            "languages": [[k, round(v * 100 / total, 1)] for k, v in langs.most_common(7)]}


# ── drawing ─────────────────────────────────────────────────────────────────
def svg(w, h, label, body, css=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}"><title>{esc(label)}</title><style>'
            f'text{{font-family:{SANS};fill:{TEXT}}}.m{{font-family:{MONO}}}'
            f'@keyframes in{{from{{opacity:0;transform:translateY(8px)}}}}'
            f'.in{{animation:in .7s cubic-bezier(.16,1,.3,1) both}}{css}'
            f'@media(prefers-reduced-motion:reduce){{*{{animation:none!important}}.pk{{display:none}}}}'
            f'</style>{body}</svg>\n')


def t(x, y, s, size=13, fill=TEXT, weight=400, cls="", anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" class="{cls}" '
            f'text-anchor="{anchor}" style="fill:{fill}" {extra}>{esc(str(s))}</text>')


def panel(w, h):
    return f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="12" fill="{BG}" stroke="{LINE}"/>'


def packet(path, color, dur, begin=0.0, r=3.2):
    return (f'<circle class="pk" r="{r}" fill="{color}"><animateMotion dur="{dur}s" begin="{begin}s" '
            f'repeatCount="indefinite" path="{path}"/></circle>')


def hero():
    w, h = 1000, 300
    nodes = [(640, 70), (720, 150), (650, 235), (800, 60), (815, 150), (800, 240), (905, 95), (915, 200), (965, 150)]
    links = [(0, 1), (2, 1), (0, 3), (1, 3), (1, 4), (1, 5), (2, 5), (3, 6), (4, 6), (4, 7), (5, 7), (6, 8), (7, 8)]
    b = [f'<defs><radialGradient id="g" cx="78%" cy="50%" r="60%"><stop offset="0" stop-color="#0b2a5c"/>'
         f'<stop offset="1" stop-color="{BG}"/></radialGradient></defs>',
         f'<rect width="{w}" height="{h}" rx="14" fill="url(#g)"/>']
    for i, (a, c) in enumerate(links):
        (x1, y1), (x2, y2) = nodes[a], nodes[c]
        p = f"M{x1} {y1}L{x2} {y2}"
        b.append(f'<path d="{p}" stroke="{BLUE}" stroke-opacity=".35"/>')
        b.append(packet(p, "#cfe4ff", 1.8 + i % 4 * .5, i * .27, 2.4))
    for i, (x, y) in enumerate(nodes):
        b.append(f'<circle cx="{x}" cy="{y}" r="15" fill="{BLUE}" opacity=".14" class="p" style="animation-delay:{i*.3:.1f}s"/>'
                 f'<circle cx="{x}" cy="{y}" r="5.5" fill="{BLUE}"/>')
    b += [t(48, 82, "AI ENGINEER  /  FULL STACK DEVELOPER  /  FOUNDER", 13, BLUE, 600, "m in"),
          t(46, 142, "Harold Daniel", 52, TEXT, 700, "in", extra='letter-spacing="-1.5"'),
          t(46, 196, "Cayan", 52, BLUE, 700, "in", extra='letter-spacing="-1.5"'),
          t(48, 236, "I engineer the system around the model:", 16, MUTED, 400, "in"),
          t(48, 260, "agent graphs, enforced gates, and evidence.", 16, MUTED, 400, "in")]
    return svg(w, h, "Harold Daniel Cayan. AI engineer, full stack developer and founder.", "".join(b),
               "@keyframes p{50%{opacity:.4}}.p{animation:p 3s ease-in-out infinite}")


PHASES = [
    ("IDEA", BLUE, ["product-analyst", "ux-researcher"], "problem.md"),
    ("PLAN", BLUE, ["system-architect", "data-architect", "api-designer", "ui-designer", "security-architect",
                    "devops-planner", "red-team-critic"], "critique answered"),
    ("TEST", AMBER, ["test-designer", "a11y-perf-budgeter"], "a red run"),
    ("CREATE", VIOLET, ["backend-engineer", "frontend-engineer", "db-engineer", "infra-engineer"], "the same run, green"),
    ("VERIFY", GREEN, ["code-reviewer", "security-auditor", "qa-runner", "perf-a11y-auditor", "seo-auditor"],
     "reports on file"),
    ("DOCUMENT", BLUE, ["doc-writer", "memory-curator", "report-generator"], "docs + graph rebuilt"),
]


def pipeline():
    w, h, cw, gap, nh, top = 1000, 520, 138, 27, 27, 118
    mid = 262
    b = [panel(w, h), t(24, 36, "IPTCVD agent graph", 18, TEXT, 700),
         t(24, 57, "24 agents, 6 phases. Work moves only when a gate finds evidence on disk.", 13, MUTED),
         t(976, 36, "conductor", 13, TEXT, 600, "m", "end"),
         t(976, 55, "routes, never writes code", 12, MUTED, 400, "", "end")]
    cols = []
    for i, (_, _, agents, _) in enumerate(PHASES):
        x = 20 + i * (cw + gap)
        y0 = mid - (len(agents) * (nh + 6) - 6) / 2
        cols.append([(x, y0 + j * (nh + 6)) for j in range(len(agents))])
    for i in range(5):
        gx, color = cols[i][0][0] + cw + gap / 2, PHASES[i + 1][1]
        for k, (x, y) in enumerate(cols[i]):
            p = f"M{x+cw} {y+nh/2:.1f}Q{gx-3} {y+nh/2:.1f} {gx} {mid}"
            b.append(f'<path d="{p}" fill="none" stroke="{PHASES[i][1]}" stroke-opacity=".45"/>')
            b.append(packet(p, PHASES[i][1], 2.4, round(i * .4 + k * .17, 2), 2.4))
        for k, (x, y) in enumerate(cols[i + 1]):
            p = f"M{gx} {mid}Q{gx+3} {y+nh/2:.1f} {x} {y+nh/2:.1f}"
            b.append(f'<path d="{p}" fill="none" stroke="{color}" stroke-opacity=".45"/>')
            b.append(packet(p, color, 2.4, round(.8 + i * .4 + k * .17, 2), 2.4))
        b.append(f'<rect x="{gx-6}" y="{mid-6}" width="12" height="12" transform="rotate(45 {gx} {mid})" '
                 f'fill="{BG}" stroke="{TEXT}" stroke-width="1.6"/>')
    for (name, color, agents, proof), pts in zip(PHASES, cols):
        x = pts[0][0]
        b.append(t(x + cw / 2, top - 22, name, 14, color, 700, "", "middle", 'letter-spacing="1"'))
        for a, (px, py) in zip(agents, pts):
            hot = a == "red-team-critic"
            b.append(f'<rect x="{px}" y="{py:.1f}" width="{cw}" height="{nh}" rx="6" fill="{PANEL}" '
                     f'stroke="{RED if hot else color}" stroke-opacity="{1 if hot else .55}"/>')
            b.append(t(px + cw / 2, round(py + 18, 1), a, 12, TEXT, 400, "m", "middle"))
        b.append(t(x + cw / 2, 410, "closes on", 11, MUTED, 400, "", "middle"))
        b.append(t(x + cw / 2, 427, proof, 12, TEXT, 600, "", "middle"))
    a, c = 20 + 5 * (cw + gap) + cw / 2, 20 + (cw + gap) + cw / 2
    p = f"M{a} 438V474H{c}V438"
    b.append(f'<path d="{p}" fill="none" stroke="{BLUE}" stroke-dasharray="5 6" class="d"/>')
    b.append(packet(p, "#cfe4ff", 5, 0, 3.6))
    b.append(f'<rect x="{(a+c)/2-205}" y="462" width="410" height="24" fill="{BG}"/>')
    b.append(t((a + c) / 2, 479, "code graph + agent memory feed the next plan", 14, BLUE, 600, "", "middle"))
    b.append(t(24, 506, "◇ = gate enforced by a shell hook, not by a prompt", 12, MUTED))
    return svg(w, h, "IPTCVD agent graph: idea, plan, test, create, verify, document, with a gate between each phase "
               "and a feedback loop from documentation to planning.", "".join(b),
               "@keyframes d{to{stroke-dashoffset:22}}.d{animation:d 1.4s linear infinite}")


def stats(d):
    w, h = 490, 230
    cells = [(f"{d['commits_total']:,}", "commits, all time"), (f"{d['commits_year']:,}", "commits, last 12 months"),
             (d["active_days_year"], "active days, last 12 months"), (d["longest_streak"], "longest daily streak"),
             (d["repos"], "repositories counted"), ("24", "agents in my pipeline")]
    b = [panel(w, h), t(22, 34, "By the numbers", 16, BLUE, 700)]
    for i, (n, l) in enumerate(cells):
        x, y = 22 + (i % 2) * 234, 78 + (i // 2) * 54
        b.append(f'<g class="in" style="animation-delay:{i*.09:.2f}s">{t(x, y, n, 26, TEXT, 700)}{t(x, y+18, l, 12, MUTED)}</g>')
    return svg(w, h, "; ".join(f"{n} {l}" for n, l in cells), "".join(b))


def languages(d):
    w, h = 490, 230
    b = [panel(w, h), t(22, 34, "Languages by code size", 16, BLUE, 700)]
    rows = d["languages"][:6]
    top = max(p for _, p in rows)
    for i, (n, p) in enumerate(rows):
        y, bw = 62 + i * 27, max(3, 270 * p / top)
        b.append(t(22, y + 10, n, 13) + f'<rect x="126" y="{y}" width="{bw:.0f}" height="11" rx="4" fill="{LANG.get(n, BLUE)}" '
                 f'class="b" style="animation-delay:{i*.08:.2f}s"/>' + t(134 + bw, y + 10, f"{p}%", 12, MUTED, 400, "m"))
    return svg(w, h, "Languages: " + ", ".join(f"{n} {p}%" for n, p in rows), "".join(b),
               "@keyframes b{from{transform:scaleX(0)}}.b{transform-box:fill-box;transform-origin:left;animation:b .9s cubic-bezier(.16,1,.3,1) both}")


def activity(d):
    w, h, base = 1000, 210, 168
    top, since = max(d["weeks"]) or 1, dt.date.fromisoformat(d["since"])
    b = [panel(w, h), t(24, 34, "Commits per week, last 12 months", 16, BLUE, 700),
         t(976, 34, f"public + private, counted {d['as_of']}", 12, MUTED, 400, "", "end"),
         f'<path d="M24 {base+.5}H976" stroke="{LINE}"/>']
    month_shown, peak_shown = None, False
    for i, n in enumerate(d["weeks"]):
        x, bh = 24 + i * 18.35, 104 * n / top
        if n:
            b.append(f'<rect x="{x:.1f}" y="{base-bh:.1f}" width="14" height="{bh:.1f}" rx="3" fill="{BLUE if n == top else DEEP}" '
                     f'class="v" style="animation-delay:{i*.018:.2f}s"/>')
        if n == top and not peak_shown:
            peak_shown = True
            b.append(t(round(x + 7, 1), round(base - bh - 7, 1), n, 12, TEXT, 600, "", "middle"))
        month = (since + dt.timedelta(days=i * 7)).strftime("%b")
        ahead = (since + dt.timedelta(days=i * 7 + 14)).strftime("%b")
        if month != month_shown and (i or month == ahead):  # skip a sliver of a first month
            month_shown = month
            b.append(t(round(x, 1), base + 22, month, 12, MUTED))
    return svg(w, h, f"Commits per week over the last 12 months, peaking at {top}.", "".join(b),
               "@keyframes v{from{transform:scaleY(0)}}.v{transform-box:fill-box;transform-origin:bottom;animation:v .8s cubic-bezier(.16,1,.3,1) both}")


PROJECTS = [
    ("iptcvd-pipeline", "IPTCVD-Pipeline", "AI ENGINEERING", "Shell",
     "A governed multi-agent delivery pipeline for Claude Code. Shell hooks, not prompts, decide when code may be written.",
     ["Agents", "Hooks", "MCP", "Mutation tests"]),
    ("galapagos-realty", "Realty Platform", "GALAPAGOS SYSTEMS INC.", "PHP",
     "Lots, buyers, billing, agents and payouts for realty companies: 13 modules on one auditable core. Private.",
     ["Laravel 13", "React 19", "PostGIS"]),
    ("phoniphaleia-vs", "Phoniphaleia", "APPLIED CRYPTOGRAPHY", "Python",
     "Web voting with Paillier homomorphic encryption, zero-knowledge proofs and Shamir secret sharing.",
     ["Flask", "Next.js", "Circom", "PostgreSQL"]),
    ("luna", "Luna", "INTERNAL PLATFORM", "TypeScript",
     "HR in one place: time, leave, payroll, payslips and analytics, with passkey sign-in and live updates.",
     ["Laravel", "React", "Reverb", "Anime.js"]),
    ("drmd-ect-system", "DRMD-ECT System", "PUBLIC SECTOR", "Vue",
     "Cash-assistance payroll for disaster victims across the Davao Region, built with DSWD Region XI.",
     ["Laravel", "Vue", "MySQL"]),
    ("paul-aws", "Paul-AWS Payroll", "BUSINESS SYSTEM", "Vue",
     "Payroll management for an air and water company in Davao, with PDF, Word and Excel exports.",
     ["Laravel", "Vue", "Inertia"]),
]


def project(i, name, kind, lang, desc, tags):
    w, h = 490, 178
    b = [panel(w, h), t(22, 36, kind, 11, BLUE, 600, "m", extra='letter-spacing="1"'), t(22, 62, name, 20, TEXT, 700)]
    b += [t(22, 88 + k * 19, l, 13.5, MUTED) for k, l in enumerate(textwrap.wrap(desc, 66))]
    x = 22
    for g in tags:
        tw = len(g) * 7.3 + 18
        b.append(f'<rect x="{x:.0f}" y="138" width="{tw:.0f}" height="23" rx="11.5" fill="{PANEL}" stroke="{LINE}"/>'
                 + t(round(x + tw / 2, 1), 154, g, 12, TEXT, 400, "m", "middle"))
        x += tw + 7
    b.append(f'<circle cx="462" cy="32" r="5" fill="{LANG.get(lang, BLUE)}"/>' + t(450, 36, lang, 12, MUTED, 400, "", "end"))
    p = f"M12 .5H{w-12}"
    b.append(packet(p, BLUE, 4 + i * .5, i * .4, 2.6))
    return svg(w, h, f"{name}: {desc}", "".join(b))


def main():
    token = os.environ.get("METRICS_TOKEN")
    if "--refresh" in sys.argv:
        if token:
            DATA.write_text(json.dumps(refresh(token), indent=1) + "\n")
        else:
            print("::notice::METRICS_TOKEN is not set, so the last full count is kept.")
    d = json.loads(DATA.read_text())
    OUT.mkdir(exist_ok=True)
    cards = {"hero": hero(), "pipeline": pipeline(), "stats": stats(d), "languages": languages(d), "activity": activity(d)}
    for i, (slug, *rest) in enumerate(PROJECTS):
        cards[f"project-{slug}"] = project(i, *rest)
    for k, v in cards.items():
        (OUT / f"{k}.svg").write_text(v, encoding="utf-8")


if __name__ == "__main__":
    main()
