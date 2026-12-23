"""Build auto-updated SVGs for kkli08: contribution heatmap + 3-up open-source cards.

- Contribution calendar reads github.com/kkli08 directly (matching public profile
  counts including private contributions without exposing private repository names).
- Open-source cards fetch live star counts for AReaL, vLLM, and OceanBase via the
  GitHub API, falling back to stored baseline counts if rate-limited or offline.

Run: python3 scripts/build_cards.py dist
"""

import datetime as dt
import html as html_lib
import json
import os
import re
import sys
import urllib.request

USER = "kkli08"
OUT = sys.argv[1] if len(sys.argv) > 1 else "dist"
SANS = 'ui-sans-serif,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif'
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

THEMES = {
    "light": dict(
        bg="#ffffff",
        border="#e5e7eb",
        text="#0b1220",
        sub="#4b5563",
        mono="#94a3b8",
        acc="#1f7a8c",
        acc_soft="#e6f4f7",
        levels=["#eef2f4", "#d3ebf0", "#95cfd9", "#4ba3b5", "#1f7a8c"],
        sweep="#1f7a8c",
    ),
    "dark": dict(
        bg="#0d1117",
        border="#30363d",
        text="#e6edf3",
        sub="#9da7b3",
        mono="#6e7681",
        acc="#64c4d4",
        acc_soft="#122c36",
        levels=["#161b22", "#14303a", "#1f5a69", "#3c94a6", "#7cd5e3"],
        sweep="#ffffff",
    ),
}

OSS_REPOS = [
    ("areal", "TRAINING & RL", "AReaL", "areal-project/AReaL", 5982),
    ("vllm", "INFERENCE & SERVING", "vLLM", "vllm-project/vllm", 99366),
    ("oceanbase", "DATABASE KERNEL", "OceanBase", "oceanbase/oceanbase", 10485),
]


def esc(s):
    return html_lib.escape(str(s), quote=True)


def get(url, headers=None):
    req = urllib.request.Request(
        url, headers={"User-Agent": "profile-cards", **(headers or {})}
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode()


def fmt_stars(n):
    if n >= 100_000:
        return f"{n / 1000:.0f}k"
    if n >= 10_000:
        return f"{n / 1000:.1f}k".replace(".0k", "k")
    if n >= 1_000:
        return f"{n / 1000:.1f}k"
    return str(n)


def fetch_oss_stars():
    headers = {"Accept": "application/vnd.github+json"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    result = {}
    for slug, _, _, repo, fallback in OSS_REPOS:
        try:
            data = json.loads(get(f"https://api.github.com/repos/{repo}", headers))
            result[slug] = int(data["stargazers_count"])
        except Exception as e:
            print(f"stars fallback for {repo}: {e}")
            result[slug] = fallback
    return result


def oss_card_svg(category, name, repo, star_count, c):
    W, H = 390, 148
    star_str = f"★ {fmt_stars(star_count)}"
    pill_w = max(72, len(star_str) * 9 + 22)
    pill_x = W - 30 - pill_w
    aria = esc(f"{category}: {name} ({repo}), {fmt_stars(star_count)} GitHub stars")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{aria}">
<style>
.cat{{font:600 12px {MONO};fill:{c["acc"]};letter-spacing:1.7px}}
.nm{{font:700 32px {SANS};fill:{c["text"]};letter-spacing:-1px}}
.slug{{font:500 13px {MONO};fill:{c["mono"]};letter-spacing:.4px}}
.st{{font:600 13px {MONO};fill:{c["acc"]};letter-spacing:.4px}}
.ar{{font:400 18px {SANS};fill:{c["mono"]};opacity:.75}}
</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{c["bg"]}" stroke="{c["border"]}"/>
<rect x="30" y="34" width="16" height="3" rx="1.5" fill="{c["acc"]}"/>
<text class="cat" x="54" y="40">{esc(category)}</text>
<text class="ar" x="{W - 30}" y="42" text-anchor="end">↗</text>
<text class="nm" x="30" y="88">{esc(name)}</text>
<rect x="{pill_x}" y="65" width="{pill_w}" height="28" rx="8" fill="{c["acc_soft"]}"/>
<text class="st" x="{pill_x + pill_w / 2:.1f}" y="84" text-anchor="middle">{esc(star_str)}</text>
<text class="slug" x="30" y="121">{esc(repo)}</text>
</svg>
'''


def calendar():
    html = get(
        f"https://github.com/users/{USER}/contributions",
        {"X-Requested-With": "XMLHttpRequest"},
    )
    tips = {}
    for tid, text in re.findall(
        r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)</tool-tip>', html
    ):
        m = re.match(r"\s*(No|[\d,]+) contributions?", text)
        if m:
            tips[tid] = 0 if m.group(1) == "No" else int(m.group(1).replace(",", ""))

    days, counts = [], {}
    for td in re.findall(r"<td[^>]*ContributionCalendar-day[^>]*>", html):
        d = re.search(r'data-date="([\d-]+)"', td)
        lv = re.search(r'data-level="(\d)"', td)
        tid = re.search(r'id="([^"]+)"', td)
        if d and lv:
            day = dt.date.fromisoformat(d.group(1))
            days.append((day, int(lv.group(1))))
            counts[day] = tips.get(tid.group(1)) if tid else None

    days.sort()
    if sum(v is None for v in counts.values()) > 5:
        raise SystemExit("calendar tooltips missing")

    total = re.search(
        r"([\d,]+)\s+contributions?\s+in the last year", re.sub(r"\s+", " ", html)
    )
    if len(days) < 300 or not total:
        raise SystemExit(f"calendar parse failed: {len(days)} days, total={total}")

    clean_counts = {k: v or 0 for k, v in counts.items()}
    return days, total.group(1), clean_counts


def compute_metrics(days, counts):
    best = run = 0
    for d, _ in days:
        run = run + 1 if counts[d] > 0 else 0
        best = max(best, run)
    busiest = max(counts.values()) if counts else 0
    return best, busiest


def grid_svg(days, total, best, busiest, c):
    W, PAD, TOP = 1200, 56, 94
    first = days[0][0] - dt.timedelta(days=(days[0][0].weekday() + 1) % 7)
    cols = (days[-1][0] - first).days // 7 + 1
    pitch = (W - 2 * PAD) / cols
    size = pitch - 4
    H = TOP + 7 * pitch + 58

    cells, months, seen = [], [], set()
    for d, lv in days:
        col, row = (d - first).days // 7, (d.weekday() + 1) % 7
        x, y = PAD + col * pitch, TOP + row * pitch
        cells.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{size:.1f}" height="{size:.1f}" '
            f'rx="3.2" fill="{c["levels"][lv]}"/>'
        )
        if d.day <= 7 and row == 0 and (d.year, d.month) not in seen and col < cols - 2:
            seen.add((d.year, d.month))
            months.append(
                f'<text class="m" x="{x:.1f}" y="{TOP - 14}">{d.strftime("%b").upper()}</text>'
            )

    last_d, _ = days[-1]
    lc, lr = (last_d - first).days // 7, (last_d.weekday() + 1) % 7
    lx, ly = PAD + lc * pitch + size / 2, TOP + lr * pitch + size / 2

    box, step = size * 0.72, size * 0.72 + 5
    legend_x = W - PAD - 46 - 5 * step
    legend = "".join(
        f'<rect x="{legend_x + i * step:.1f}" y="{H - 41:.1f}" '
        f'width="{box:.1f}" height="{box:.1f}" rx="2.6" fill="{col}"/>'
        for i, col in enumerate(c["levels"])
    )
    sweep_w = pitch * 3
    today_label = dt.date.today().strftime("%d %b %Y").upper()

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H:.0f}" width="{W}" height="{H:.0f}" role="img" aria-label="{esc(total)} contributions in the last year, longest streak {best} days, busiest day {busiest}">
<style>
.t{{font:500 15.5px {SANS};fill:{c["sub"]}}}
.n{{font:700 16.5px {SANS};fill:{c["acc"]}}}
.sep{{font:500 15.5px {SANS};fill:{c["mono"]}}}
.m,.l{{font:500 13px {MONO};fill:{c["mono"]};letter-spacing:1.4px}}
.sw{{animation:sw 9s cubic-bezier(.45,0,.25,1) infinite}}
.ring{{fill:none;stroke:{c["acc"]};stroke-width:2;transform-box:fill-box;transform-origin:center;animation:ring 2.4s ease-out infinite}}
@keyframes sw{{0%{{transform:translateX(-{sweep_w:.0f}px);opacity:0}}8%{{opacity:1}}70%{{opacity:1}}78%,100%{{transform:translateX({W:.0f}px);opacity:0}}}}
@keyframes ring{{0%{{transform:scale(.7);opacity:.9}}100%{{transform:scale(2.2);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.sw,.ring{{animation:none}}.sw{{opacity:0}}}}
</style>
<defs>
<linearGradient id="sg" x1="0" x2="1"><stop offset="0" stop-color="{c["sweep"]}" stop-opacity="0"/><stop offset=".5" stop-color="{c["sweep"]}" stop-opacity=".16"/><stop offset="1" stop-color="{c["sweep"]}" stop-opacity="0"/></linearGradient>
<clipPath id="cp"><rect x="{PAD - 6}" y="{TOP - 6}" width="{W - 2 * PAD + 12}" height="{7 * pitch + 8:.1f}" rx="6"/></clipPath>
</defs>
<rect x="1" y="1" width="{W - 2}" height="{H - 2:.0f}" rx="18" fill="{c["bg"]}" stroke="{c["border"]}"/>
<text class="m" x="{PAD}" y="45">CONTRIBUTIONS · LAST 12 MONTHS</text>
<text x="{W - PAD}" y="46" text-anchor="end"><tspan class="n">{esc(total)}</tspan><tspan class="t" dx="6">contributions</tspan><tspan class="sep" dx="12">·</tspan><tspan class="n" dx="12">{best}d</tspan><tspan class="t" dx="5">longest streak</tspan><tspan class="sep" dx="12">·</tspan><tspan class="n" dx="12">{busiest:,}</tspan><tspan class="t" dx="5">busiest day</tspan></text>
{"".join(months)}
{"".join(cells)}
<g clip-path="url(#cp)"><rect class="sw" x="0" y="{TOP - 6}" width="{sweep_w:.0f}" height="{7 * pitch + 8:.1f}" fill="url(#sg)"/></g>
<circle class="ring" cx="{lx:.1f}" cy="{ly:.1f}" r="{size / 2:.1f}"/>
<text class="l" x="{legend_x - 10:.1f}" y="{H - 31:.1f}" text-anchor="end">LESS</text>
{legend}
<text class="l" x="{legend_x + 5 * step + 7:.1f}" y="{H - 31:.1f}">MORE</text>
<text class="l" x="{PAD}" y="{H - 31:.1f}">UPDATED {today_label}</text>
</svg>
'''


def main():
    os.makedirs(OUT, exist_ok=True)
    days, total, counts = calendar()
    best, busiest = compute_metrics(days, counts)
    stars = fetch_oss_stars()

    for name, palette in THEMES.items():
        suffix = "" if name == "light" else "-dark"
        with open(f"{OUT}/contributions{suffix}.svg", "w") as f:
            f.write(grid_svg(days, total, best, busiest, palette))
        for slug, category, title, repo, _ in OSS_REPOS:
            with open(f"{OUT}/oss-{slug}{suffix}.svg", "w") as f:
                f.write(oss_card_svg(category, title, repo, stars[slug], palette))

    stats = {
        "contributions": total,
        "longest_streak_days": best,
        "busiest_day": busiest,
        "oss_stars": stars,
        "updated": dt.date.today().isoformat(),
    }
    with open(f"{OUT}/stats.json", "w") as f:
        json.dump(stats, f, indent=2)

    print(
        f"{len(days)} days, {total} contributions, longest streak {best}d, busiest day {busiest}, stars={stars}"
    )


if __name__ == "__main__":
    main()
