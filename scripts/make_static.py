"""Static profile art: 2x2 focus area tiles and career path timeline.

Run: python3 scripts/make_static.py assets
"""

import html
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"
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
        line="#e5e7eb",
    ),
    "dark": dict(
        bg="#0d1117",
        border="#30363d",
        text="#e6edf3",
        sub="#9da7b3",
        mono="#6e7681",
        acc="#64c4d4",
        line="#30363d",
    ),
}

TILES = [
    (
        "posttrain",
        "01 · POST-TRAINING",
        "Train",
        [
            "Large-scale post-training infrastructure:",
            "RL, on-policy distillation, world models,",
            "and distributed training orchestration.",
        ],
        "XPENG ROBOTICS · AREAL CONTRIBUTOR",
        True,
    ),
    (
        "inference",
        "02 · INFERENCE",
        "Serve",
        [
            "High-throughput model serving, Ray worker",
            "lifecycle reliability, and low-latency",
            "weight sync across training & inference.",
        ],
        "VLLM · SGLANG · RAY",
        True,
    ),
    (
        "storage",
        "03 · STORAGE & DB",
        "Store",
        [
            "LSM-tree storage engines, buffer pool",
            "management, vector indexing, and",
            "SQL execution kernel internals.",
        ],
        "ANT GROUP OCEANBASE · VELOXDB",
        True,
    ),
    (
        "systems",
        "04 · GPU & SYSTEMS",
        "Compute",
        [
            "Low-level systems software in C++, CUDA,",
            "and Rust — parallel primitives, memory",
            "lifecycles, and performance profiling.",
        ],
        "C++ · CUDA · RUST · MPI",
        True,
    ),
]

PATH = [
    ("2019–23", "University of Alberta", "B.Sc. Computer Science"),
    ("2024–25", "University of Toronto", "M.Eng. ECE"),
    ("2024–25", "Ant Group", "OceanBase Kernel"),
    ("2026", "XPENG Robotics", "Post-Training Infra"),
]


def esc(s):
    return html.escape(s, quote=True)


def tile_svg(t, c):
    _, label, title, body, foot, linked = t
    W, H = 600, 300
    lines = "".join(
        f'<text class="b" x="40" y="{176 + i * 27}">{esc(s)}</text>'
        for i, s in enumerate(body)
    )
    arrow = f'<text class="ar" x="{W - 38}" y="48" text-anchor="end">↗</text>' if linked else ""
    aria = esc(f"{label}: {title}. {' '.join(body)}")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{aria}">
<style>
.l{{font:600 14px {MONO};fill:{c["acc"]};letter-spacing:2px}}
.n{{font:700 62px {SANS};fill:{c["text"]};letter-spacing:-2.4px}}
.b{{font:400 19px {SANS};fill:{c["sub"]}}}
.s{{font:500 12.5px {MONO};fill:{c["mono"]};letter-spacing:1.4px}}
.ar{{font:400 20px {SANS};fill:{c["mono"]};opacity:.75}}
</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{c["bg"]}" stroke="{c["border"]}"/>
<rect x="40" y="38" width="22" height="3" rx="1.5" fill="{c["acc"]}"/>
<text class="l" x="72" y="45">{esc(label)}</text>
{arrow}
<text class="n" x="38" y="128">{esc(title)}</text>
{lines}
<text class="s" x="40" y="{H - 30}">{esc(foot)}</text>
</svg>
'''


def path_svg(c):
    W, H, X0, X1, Y = 1200, 232, 165, 1035, 106
    step = (X1 - X0) / (len(PATH) - 1)
    nodes = []
    for i, (yr, org, role) in enumerate(PATH):
        x = X0 + i * step
        last = i == len(PATH) - 1
        delay = 0.20 + i * 0.22
        if last:
            dot = (
                f'<circle class="pulse" cx="{x:.0f}" cy="{Y}" r="9" '
                f'style="animation-delay:{delay + 0.55:.2f}s"/>'
                f'<circle cx="{x:.0f}" cy="{Y}" r="7" fill="{c["acc"]}"/>'
            )
            now = f'<text class="now" x="{x:.0f}" y="{Y - 50}" text-anchor="middle">NOW</text>'
        else:
            dot = (
                f'<circle cx="{x:.0f}" cy="{Y}" r="6" fill="{c["bg"]}" '
                f'stroke="{c["acc"]}" stroke-width="2.5"/>'
            )
            now = ""
        nodes.append(
            f'''<g class="node" style="animation-delay:{delay:.2f}s">
<text class="yr" x="{x:.0f}" y="{Y - 26}" text-anchor="middle">{esc(yr)}</text>{now}{dot}
<text class="org" x="{x:.0f}" y="{Y + 44}" text-anchor="middle">{esc(org)}</text>
<text class="role" x="{x:.0f}" y="{Y + 68}" text-anchor="middle">{esc(role)}</text></g>'''
        )

    aria = esc("Path: " + "; ".join(f"{y} {o}, {r}" for y, o, r in PATH))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{aria}">
<style>
.yr{{font:600 13.5px {MONO};fill:{c["mono"]};letter-spacing:1.6px}}
.now{{font:700 12px {MONO};fill:{c["acc"]};letter-spacing:2px}}
.org{{font:700 18.5px {SANS};fill:{c["text"]};letter-spacing:-.3px}}
.role{{font:400 14.5px {SANS};fill:{c["sub"]}}}
.track{{stroke:{c["line"]};stroke-width:2}}
.draw{{stroke:{c["acc"]};stroke-width:2;stroke-dasharray:{X1 - X0};stroke-dashoffset:{X1 - X0};animation:draw 1.4s cubic-bezier(.6,0,.2,1) .15s forwards}}
.node{{opacity:0;animation:in .5s ease-out forwards}}
.pulse{{fill:none;stroke:{c["acc"]};stroke-width:2;transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-out infinite}}
@keyframes draw{{to{{stroke-dashoffset:0}}}}
@keyframes in{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
@keyframes pulse{{0%{{transform:scale(.8);opacity:.9}}100%{{transform:scale(2.4);opacity:0}}}}
@media (prefers-reduced-motion:reduce){{.draw{{animation:none;stroke-dashoffset:0}}.node{{animation:none;opacity:1}}.pulse{{animation:none;opacity:0}}}}
</style>
<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="18" fill="{c["bg"]}" stroke="{c["border"]}"/>
<line class="track" x1="{X0}" y1="{Y}" x2="{X1}" y2="{Y}"/>
<line class="draw" x1="{X0}" y1="{Y}" x2="{X1}" y2="{Y}"/>
{"".join(nodes)}
</svg>
'''


def main():
    os.makedirs(OUT, exist_ok=True)
    for name, palette in THEMES.items():
        sfx = "" if name == "light" else "-dark"
        for t in TILES:
            with open(f"{OUT}/area-{t[0]}{sfx}.svg", "w") as f:
                f.write(tile_svg(t, palette))
        with open(f"{OUT}/path{sfx}.svg", "w") as f:
            f.write(path_svg(palette))
    print("static ok")


if __name__ == "__main__":
    main()
