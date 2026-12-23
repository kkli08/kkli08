"""Profile hero banner v3 for kkli08.

Run: python3 assets/make_banner.py assets

Broad, full-stack visual language for Post-Training & AI Infrastructure:
- Left zone: identity, broad systems thesis (post-training, world models,
  distributed training & serving), XPENG Robotics badge, cycling stack ticker
- Right upper zone: unified training/serving systems fabric
    INFERENCE (parallel generation streams) -> SIGNALS (RL · KD · WM)
    -> TRAINING (4x2 TP · PP · CP GPU rank grid) -> WEIGHT SYNC return bus
- Right lower zone: SYSTEMS TELEMETRY mini-panel (rising THROUGHPUT curve,
  soft area tint, live frontier beacon, and bounded dashed MEM BOUND)
"""

import html
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "assets"

SANS = 'ui-sans-serif,-apple-system,"Segoe UI",Helvetica,Arial,sans-serif'
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"

THEMES = {
    "light": dict(
        bg="#ffffff",
        border="#e5e7eb",
        grid="#e6ecef",
        name="#0b1220",
        sheen="#3c6e7c",
        sub="#4b5563",
        mono="#8a96a6",
        acc="#1f7a8c",
        acc_soft="#e4f3f6",
        glow="#5db2c2",
        indigo="#4f6cb0",
        indigo_soft="#e8eefb",
        panel="#fafcfd",
        panel_b="#dce6eb",
        bar_bg="#eaf1f4",
        tile_bg="#edf4f7",
        wire="#cfdce3",
        aur1="#dff1f5",
        aur2="#e5eaf9",
        aur_op=".95",
        live="#10b981",
        head="#ffffff",
    ),
    "dark": dict(
        bg="#0d1117",
        border="#30363d",
        grid="#19232c",
        name="#e6edf3",
        sheen="#ffffff",
        sub="#9da7b3",
        mono="#6e7681",
        acc="#64c4d4",
        acc_soft="#122c36",
        glow="#9ee0eb",
        indigo="#8aa4e8",
        indigo_soft="#17233d",
        panel="#101720",
        panel_b="#23313d",
        bar_bg="#18242e",
        tile_bg="#16232e",
        wire="#263945",
        aur1="#103542",
        aur2="#182447",
        aur_op=".62",
        live="#34d399",
        head="#ffffff",
    ),
}

TICKER = [
    "RL · DISTILLATION · WORLD MODELS",
    "DISTRIBUTED TRAINING & SERVING INFRA",
    "C++ · CUDA · RUST · PYTHON · HONG KONG",
]


def esc(s):
    return html.escape(s, quote=True)


def inference_bars(c):
    """4 staggered animated parallel generation/serving streams inside INFERENCE."""
    rows = [
        (82, 118, 2.8, 0.0),
        (95, 96, 3.2, 0.7),
        (108, 124, 2.5, 1.3),
        (121, 86, 3.0, 0.35),
    ]
    out = []
    for i, (y, max_w, dur, delay) in enumerate(rows):
        x0 = 588
        track_w = 122
        out.append(
            f'<rect x="{x0}" y="{y}" width="{track_w}" height="6" rx="3" fill="{c["bar_bg"]}"/>'
        )
        col = c["acc"] if i % 2 == 0 else c["glow"]
        mid_w = round(max_w * 0.42)
        out.append(
            f'<rect class="tok" x="{x0}" y="{y}" width="{max_w}" height="6" rx="3" fill="{col}" opacity=".85">'
            f'<animate attributeName="width" values="{mid_w};{max_w};{max_w};{mid_w}" '
            f'keyTimes="0;.55;.82;1" dur="{dur:.1f}s" begin="{delay:.2f}s" '
            f'calcMode="spline" keySplines="0.2 0.7 0.3 1;0 0 1 1;0.4 0 0.2 1" repeatCount="indefinite"/>'
            f"</rect>"
        )
    return "".join(out)


def training_grid(c):
    """4x2 distributed GPU rank micro-tiles inside TRAINING."""
    out = []
    x0, y0 = 980, 82
    tw, th, gx, gy = 28, 18, 34, 24
    phases = [0.0, 0.35, 0.70, 1.05, 0.20, 0.55, 0.90, 1.25]
    for r in range(2):
        for col in range(4):
            idx = r * 4 + col
            x = x0 + col * gx
            y = y0 + r * gy
            delay = phases[idx]
            out.append(
                f'<rect x="{x}" y="{y}" width="{tw}" height="{th}" rx="3.5" '
                f'fill="{c["tile_bg"]}" stroke="{c["panel_b"]}" stroke-width="1"/>'
            )
            out.append(
                f'<rect class="rank" x="{x + 1}" y="{y + 1}" width="{tw - 2}" height="{th - 2}" rx="2.8" '
                f'fill="{c["acc"]}" opacity=".22">'
                f'<animate attributeName="opacity" values=".12;.62;.18;.12" '
                f'keyTimes="0;.30;.65;1" dur="2.6s" begin="{delay:.2f}s" repeatCount="indefinite"/>'
                f"</rect>"
            )
    return "".join(out)


def fabric_wires(c):
    """Bidirectional fabric connecting INFERENCE, SIGNALS, TRAINING, and WEIGHT SYNC."""
    fwd_seg1 = "M726,74 L778,74"
    fwd_seg2 = "M912,74 L962,74"
    fwd_full = "M726,74 L964,74"

    ret_seg1 = "M964,124 L908,124"
    ret_seg2 = "M782,124 L728,124"
    ret_full = "M964,124 L726,124"

    chevrons = (
        f'<path d="M770,70 L776,74 L770,78" fill="none" stroke="{c["acc"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M956,70 L962,74 L956,78" fill="none" stroke="{c["acc"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M916,120 L910,124 L916,128" fill="none" stroke="{c["indigo"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M734,120 L728,124 L734,128" fill="none" stroke="{c["indigo"]}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>'
    )

    fwd_comets = []
    for delay in (0.0, 1.9):
        timing = f'dur="3.8s" begin="{delay:.1f}s" repeatCount="indefinite"'
        fwd_comets.append(
            f'<path class="mot" d="{fwd_full}" fill="none" stroke="url(#cg_fwd)" stroke-width="2.6" '
            f'stroke-linecap="round" stroke-dasharray="34 280" stroke-dashoffset="34" opacity=".95">'
            f'<animate attributeName="stroke-dashoffset" values="34;-242;-242" keyTimes="0;.72;1" {timing}/></path>'
            f'<circle class="mot" r="2.6" fill="{c["head"]}" opacity="0">'
            f'<animateMotion path="{fwd_full}" keyPoints="0;1;1" keyTimes="0;.72;1" calcMode="linear" {timing}/>'
            f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.06;.68;.76;1" {timing}/></circle>'
        )

    ret_comets = []
    for delay in (0.95, 2.85):
        timing = f'dur="3.8s" begin="{delay:.2f}s" repeatCount="indefinite"'
        ret_comets.append(
            f'<path class="mot" d="{ret_full}" fill="none" stroke="url(#cg_ret)" stroke-width="2.6" '
            f'stroke-linecap="round" stroke-dasharray="34 280" stroke-dashoffset="34" opacity=".9">'
            f'<animate attributeName="stroke-dashoffset" values="34;-242;-242" keyTimes="0;.72;1" {timing}/></path>'
            f'<circle class="mot" r="2.5" fill="{c["head"]}" opacity="0">'
            f'<animateMotion path="{ret_full}" keyPoints="0;1;1" keyTimes="0;.72;1" calcMode="linear" {timing}/>'
            f'<animate attributeName="opacity" values="0;1;1;0;0" keyTimes="0;.06;.68;.76;1" {timing}/></circle>'
        )

    return (
        f'<g fill="none" stroke="{c["wire"]}" stroke-width="1.5">'
        f'<path d="{fwd_seg1}"/><path d="{fwd_seg2}"/>'
        f'<path d="{ret_seg1}" stroke-dasharray="4 3"/><path d="{ret_seg2}" stroke-dasharray="4 3"/>'
        f"</g>"
        + chevrons
        + "".join(fwd_comets)
        + "".join(ret_comets)
    )


def telemetry_panel(c):
    """Lower right mini-panel: scaling throughput curve & bounded memory envelope."""
    pts = [
        (590, 241),
        (618, 239),
        (646, 237),
        (674, 233),
        (702, 234),
        (730, 228),
        (758, 225),
        (786, 226),
        (814, 220),
        (842, 216),
        (870, 217),
        (898, 212),
        (926, 209),
        (954, 210),
        (982, 206),
        (1010, 205),
        (1038, 206),
        (1066, 203),
        (1094, 202),
        (1108, 201),
    ]
    d_parts = [f"M{pts[0][0]},{pts[0][1]}"]
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]
        p1 = pts[i]
        p2 = pts[i + 1]
        p3 = pts[min(i + 2, len(pts) - 1)]
        c1x = p1[0] + (p2[0] - p0[0]) / 6
        c1y = p1[1] + (p2[1] - p0[1]) / 6
        c2x = p2[0] - (p3[0] - p1[0]) / 6
        c2y = p2[1] - (p3[1] - p1[1]) / 6
        d_parts.append(f"C{c1x:.1f},{c1y:.1f} {c2x:.1f},{c2y:.1f} {p2[0]},{p2[1]}")
    curve_d = " ".join(d_parts)
    area_d = f"{curve_d} L1108,246 L590,246 Z"

    mem_d = "M590,233 C660,232 740,230 830,230 C920,230 1010,229 1108,229"

    return f'''<g>
<rect x="572" y="168" width="556" height="90" rx="12" fill="{c["panel"]}" stroke="{c["panel_b"]}" stroke-width="1"/>
<text class="chip-m" x="590" y="188">SYSTEMS TELEMETRY</text>
<circle cx="932" cy="184" r="3" fill="{c["acc"]}"/>
<text class="chip-acc" x="941" y="188">THROUGHPUT</text>
<line x1="1028" y1="184" x2="1042" y2="184" stroke="{c["indigo"]}" stroke-width="1.5" stroke-dasharray="3 2.5"/>
<text class="chip-m" x="1048" y="188">MEM BOUND</text>
<line x1="590" y1="214" x2="1108" y2="214" stroke="{c["wire"]}" stroke-width=".75" opacity=".55"/>
<line x1="590" y1="246" x2="1108" y2="246" stroke="{c["wire"]}" stroke-width=".75" opacity=".75"/>
<path d="{area_d}" fill="url(#rew_fill)"/>
<path d="{mem_d}" fill="none" stroke="{c["indigo"]}" stroke-width="1.35" stroke-dasharray="4 3.5" opacity=".72"/>
<path class="curve" d="{curve_d}" fill="none" stroke="{c["acc"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1 1" stroke-dashoffset="0">
  <animate attributeName="stroke-dashoffset" values="1;0" dur="1.6s" begin="0.15s" fill="freeze" calcMode="spline" keySplines="0.2 0.7 0.3 1"/>
</path>
<path class="mot" d="{curve_d}" fill="none" stroke="url(#cg_fwd)" stroke-width="3.2" stroke-linecap="round" stroke-dasharray="42 620" stroke-dashoffset="42" opacity=".85" filter="url(#blur)">
  <animate attributeName="stroke-dashoffset" values="42;-560;-560" keyTimes="0;.55;1" dur="5.2s" begin="1.8s" repeatCount="indefinite"/>
</path>
<circle cx="1108" cy="201" r="3.6" fill="{c["acc"]}"/>
<circle class="mot" cx="1108" cy="201" r="3.6" fill="none" stroke="{c["acc"]}" stroke-width="1.5">
  <animate attributeName="r" values="3.6;10.5" dur="2.2s" repeatCount="indefinite"/>
  <animate attributeName="opacity" values=".85;0" dur="2.2s" repeatCount="indefinite"/>
</circle>
</g>'''


def render(c):
    n = len(TICKER)
    ticker_svg = []
    for i, s in enumerate(TICKER):
        a = i / n
        if i == 0:
            keys = [0.0, 1 / n - 0.04, 1 / n, 0.96, 1.0]
            vals = [1, 1, 0, 0, 1]
            cls = "mono ticker-first"
            base_op = "1"
        else:
            keys = [0.0, a, a + 0.03, a + 1 / n - 0.04, a + 1 / n, 1.0]
            vals = [0, 0, 1, 1, 0, 0]
            cls = "mono ticker-other"
            base_op = "0"
        ticker_svg.append(
            f'<text class="{cls}" x="210" y="250" opacity="{base_op}">{esc(s)}'
            f'<animate attributeName="opacity" values="{";".join(map(str, vals))}" '
            f'keyTimes="{";".join(f"{v:.3f}" for v in keys)}" '
            f'dur="{3.8 * n:.1f}s" repeatCount="indefinite"/></text>'
        )

    aria = esc(
        "Ke Li, AI Infrastructure and Post-Training Engineer. "
        "Building scalable post-training and AI systems: RL, distillation, world models, distributed training, and inference serving."
    )

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 300" width="1200" height="300" role="img" aria-label="{aria}">
<style>
.name{{font:700 72px {SANS};letter-spacing:-2.4px}}
.sub{{font:400 19.5px {SANS};fill:{c["sub"]}}}
.eyebrow{{font:600 13px {MONO};fill:{c["acc"]};letter-spacing:2.1px}}
.mono{{font:500 12.5px {MONO};fill:{c["mono"]};letter-spacing:1.4px}}
.pill-t{{font:600 11.5px {MONO};fill:{c["acc"]};letter-spacing:1.5px}}
.mod-t{{font:700 10.5px {MONO};fill:{c["acc"]};letter-spacing:1.4px}}
.mod-s{{font:500 9.5px {MONO};fill:{c["mono"]};letter-spacing:.6px}}
.chip-t{{font:700 10.5px {MONO};fill:{c["name"]};letter-spacing:1.4px}}
.chip-g{{font:600 10px {MONO};fill:{c["live"]};letter-spacing:1.1px}}
.chip-i{{font:600 10px {MONO};fill:{c["indigo"]};letter-spacing:1.3px}}
.chip-m{{font:500 10px {MONO};fill:{c["mono"]};letter-spacing:1.3px}}
.chip-acc{{font:600 10px {MONO};fill:{c["acc"]};letter-spacing:1.2px}}
@media (prefers-reduced-motion:reduce){{
  .curve{{stroke-dashoffset:0!important}}
  .mot,.ticker-other{{opacity:0!important}}
  .ticker-first{{opacity:1!important}}
}}
</style>
<defs>
<pattern id="g" width="20" height="20" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r=".95" fill="{c["grid"]}"/></pattern>
<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="{c["bg"]}"/><stop offset=".43" stop-color="{c["bg"]}" stop-opacity=".95"/><stop offset=".62" stop-color="{c["bg"]}" stop-opacity="0"/></linearGradient>
<linearGradient id="hair" x1="0" x2="1"><stop offset="0" stop-color="{c["acc"]}" stop-opacity="0"/><stop offset=".5" stop-color="{c["acc"]}" stop-opacity=".85"/><stop offset="1" stop-color="{c["acc"]}" stop-opacity="0"/></linearGradient>
<linearGradient id="sheen" gradientUnits="userSpaceOnUse" x1="-220" y1="0" x2="-10" y2="0">
  <stop offset="0" stop-color="{c["name"]}"/><stop offset=".5" stop-color="{c["sheen"]}"/><stop offset="1" stop-color="{c["name"]}"/>
  <animateTransform attributeName="gradientTransform" type="translate" values="0 0;500 0;500 0" keyTimes="0;.28;1" dur="7s" begin="1.8s" repeatCount="indefinite"/>
</linearGradient>
<linearGradient id="cg_fwd" gradientUnits="userSpaceOnUse" x1="726" x2="964"><stop offset="0" stop-color="{c["acc"]}"/><stop offset="1" stop-color="{c["glow"]}"/></linearGradient>
<linearGradient id="cg_ret" gradientUnits="userSpaceOnUse" x1="964" x2="726"><stop offset="0" stop-color="{c["indigo"]}"/><stop offset="1" stop-color="{c["acc"]}"/></linearGradient>
<linearGradient id="rew_fill" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["acc"]}" stop-opacity=".18"/><stop offset="1" stop-color="{c["acc"]}" stop-opacity="0"/></linearGradient>
<radialGradient id="a1"><stop offset="0" stop-color="{c["aur1"]}"/><stop offset="1" stop-color="{c["aur1"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="a2"><stop offset="0" stop-color="{c["aur2"]}"/><stop offset="1" stop-color="{c["aur2"]}" stop-opacity="0"/></radialGradient>
<filter id="blur" x="-20%" y="-80%" width="140%" height="260%"><feGaussianBlur stdDeviation="2.5"/></filter>
<clipPath id="card"><rect x="1" y="1" width="1198" height="298" rx="20"/></clipPath>
</defs>

<rect x="1" y="1" width="1198" height="298" rx="20" fill="{c["bg"]}"/>
<g clip-path="url(#card)">
  <g opacity="{c["aur_op"]}">
    <ellipse cx="760" cy="95" rx="250" ry="145" fill="url(#a1)">
      <animate attributeName="cx" values="740;840;740" dur="16s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="90;135;90" dur="13s" repeatCount="indefinite"/>
    </ellipse>
    <ellipse cx="1040" cy="220" rx="230" ry="135" fill="url(#a2)">
      <animate attributeName="cx" values="1060;960;1060" dur="18s" repeatCount="indefinite"/>
    </ellipse>
  </g>
  <rect width="1200" height="300" fill="url(#g)"/>
  <rect width="1200" height="300" fill="url(#fade)"/>
  <rect x="220" y="0" width="760" height="1.5" fill="url(#hair)"/>
</g>
<rect x="1" y="1" width="1198" height="298" rx="20" fill="none" stroke="{c["border"]}"/>

<!-- Left identity & broad thesis -->
<g>
  <circle cx="64" cy="58" r="4" fill="{c["live"]}"/>
  <circle class="mot" cx="64" cy="58" r="4" fill="none" stroke="{c["live"]}" stroke-width="1.5">
    <animate attributeName="r" values="4;11" dur="2.2s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values=".8;0" dur="2.2s" repeatCount="indefinite"/>
  </circle>
  <text class="eyebrow" x="80" y="63">AI INFRA · POST-TRAINING</text>
  <text class="name" x="56" y="140" fill="url(#sheen)">Ke Li</text>
  <text class="sub" x="60" y="182">Building scalable post-training &amp; AI systems:</text>
  <text class="sub" x="60" y="210">from GPU kernels to distributed training &amp; serving.</text>
  <rect x="60" y="234" width="136" height="24" rx="6" fill="{c["acc_soft"]}" stroke="{c["panel_b"]}" stroke-width="1"/>
  <text class="pill-t" x="128" y="250" text-anchor="middle">XPENG ROBOTICS</text>
  {"".join(ticker_svg)}
</g>

<!-- Right upper: Full-stack Training & Serving Systems Fabric -->
<g>
  {fabric_wires(c)}

  <!-- INFERENCE module -->
  <rect x="572" y="50" width="154" height="94" rx="12" fill="{c["panel"]}" stroke="{c["panel_b"]}" stroke-width="1"/>
  <text class="mod-t" x="586" y="70">INFERENCE</text>
  <text class="mod-s" x="712" y="70" text-anchor="end">SERVE</text>
  {inference_bars(c)}

  <!-- SIGNALS gate chip -->
  <rect x="780" y="54" width="130" height="40" rx="10" fill="{c["panel"]}" stroke="{c["panel_b"]}" stroke-width="1"/>
  <circle cx="795" cy="74" r="3.2" fill="{c["live"]}"/>
  <circle class="mot" cx="795" cy="74" r="3.2" fill="none" stroke="{c["live"]}" stroke-width="1.4">
    <animate attributeName="r" values="3.2;8.5" dur="1.9s" begin="0.6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values=".85;0" dur="1.9s" begin="0.6s" repeatCount="indefinite"/>
  </circle>
  <text class="chip-t" x="806" y="71">SIGNALS</text>
  <text class="chip-g" x="806" y="85">RL · KD · WM</text>

  <!-- WEIGHT SYNC chip -->
  <rect x="784" y="109" width="122" height="30" rx="8" fill="{c["indigo_soft"]}" stroke="{c["panel_b"]}" stroke-width="1"/>
  <text class="chip-i" x="845" y="128" text-anchor="middle">WEIGHT SYNC ↺</text>

  <!-- TRAINING distributed module -->
  <rect x="964" y="50" width="164" height="94" rx="12" fill="{c["panel"]}" stroke="{c["panel_b"]}" stroke-width="1"/>
  <text class="mod-t" x="978" y="70">TRAINING</text>
  <text class="mod-s" x="1114" y="70" text-anchor="end">TP·PP·CP</text>
  {training_grid(c)}
</g>

<!-- Right lower: Systems Telemetry -->
{telemetry_panel(c)}
</svg>
'''


def main():
    for theme_name, palette in THEMES.items():
        with open(f"{OUT}/banner-{theme_name}.svg", "w") as f:
            f.write(render(palette))
    print("banner v3 ok")


if __name__ == "__main__":
    main()
