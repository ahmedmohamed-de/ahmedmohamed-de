"""Generate the SVG assets used by the profile README.

Run from the repository root:  python3 scripts/build_assets.py
Edit PROJECTS / SKILLS below, then re-run to regenerate everything in assets/.
Uses only the Python standard library.
"""
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"

# ---- design tokens ---------------------------------------------------------
BG = "#0d1117"        # GitHub dark canvas
SURFACE = "#161b22"
BORDER = "#30363d"
TEXT = "#e6edf3"
MUTED = "#8b949e"
ACCENT = "#2dd4bf"    # teal
ACCENT_2 = "#0ea5e9"  # blue
SANS = "'Segoe UI', 'Helvetica Neue', Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

SKILLS = [
    ("Business Intelligence", ["Power BI", "DAX", "Power Query", "Excel"]),
    ("Data & Programming", ["SQL", "Python", "Pandas", "NumPy"]),
    ("Workflow", ["Git", "GitHub"]),
]

# slug, title, subtitle shown on the cover
PROJECTS = [
    ("maven-toys", "Maven Toys", "Business Performance Dashboard"),
    ("maven-roasters", "Maven Roasters", "Sales Analysis"),
    ("cycling-equipment", "Cycling Equipment", "Sales Analysis"),
    ("spotify-listening", "Spotify", "Listening History Analysis"),
    ("baby-births", "Baby Births", "Trend Analysis"),
]


def defs(uid: str) -> str:
    return f"""<defs>
    <linearGradient id="{uid}-accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT_2}"/>
    </linearGradient>
    <linearGradient id="{uid}-fade" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{ACCENT}" stop-opacity="0.22"/>
      <stop offset="1" stop-color="{ACCENT}" stop-opacity="0"/>
    </linearGradient>
    <pattern id="{uid}-grid" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32" fill="none" stroke="{BORDER}" stroke-width="0.6" opacity="0.55"/>
    </pattern>
  </defs>"""


def chart_motif(x0, base, w, h, uid, bars=12, seed=(3, 5, 4, 6, 5, 7, 6, 8, 7, 9, 8, 10)):
    """Small bar + trend-line chart; the profile's visual signature."""
    n = bars
    gap = w / n
    bw = gap * 0.46
    peak = max(seed)
    out, pts = [], []
    for i in range(n):
        v = seed[i % len(seed)] / peak
        bh = v * h
        x = x0 + i * gap
        out.append(
            f'<rect x="{x:.1f}" y="{base - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" '
            f'fill="{ACCENT}" opacity="{0.18 + 0.5 * i / n:.2f}"/>'
        )
        pts.append((x + bw / 2, base - bh - 14))
    line = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
    area = f"{pts[0][0]:.1f},{base:.1f} " + line + f" {pts[-1][0]:.1f},{base:.1f}"
    out.append(f'<polygon points="{area}" fill="url(#{uid}-fade)"/>')
    out.append(f'<polyline points="{line}" fill="none" stroke="url(#{uid}-accent)" stroke-width="2.5" '
               'stroke-linejoin="round" stroke-linecap="round"/>')
    lx, ly = pts[-1]
    out.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="5" fill="{BG}" stroke="{ACCENT}" stroke-width="2.5"/>')
    return "\n  ".join(out)


def banner():
    w, h = 1200, 300
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Ahmed Mohamed, Data Analyst">
  <title>Ahmed Mohamed | Data Analyst</title>
  {defs("b")}
  <rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
  <rect width="{w}" height="{h}" rx="14" fill="url(#b-grid)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="14" fill="none" stroke="{BORDER}"/>
  <rect x="64" y="78" width="4" height="132" rx="2" fill="url(#b-accent)"/>
  <text x="90" y="104" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{ACCENT}">SELECT insight FROM data;</text>
  <text x="88" y="160" font-family="{SANS}" font-size="56" font-weight="700" fill="{TEXT}">Ahmed Mohamed</text>
  <text x="90" y="200" font-family="{SANS}" font-size="24" font-weight="400" fill="{MUTED}">Data Analyst <tspan fill="{ACCENT}">·</tspan> Business Intelligence <tspan fill="{ACCENT}">·</tspan> Power BI</text>
  <text x="90" y="246" font-family="{MONO}" font-size="13" letter-spacing="1.5" fill="{MUTED}">PL-300 CERTIFIED  /  IBM DATA ANALYST  /  NTI HIREREADY</text>
  {chart_motif(760, 236, 360, 120, "b")}
  <line x1="752" y1="236.5" x2="1128" y2="236.5" stroke="{BORDER}" stroke-width="1"/>
</svg>
"""


def chip(x, y, label, fs=14):
    w = len(label) * fs * 0.62 + 28
    return w, (
        f'<rect x="{x:.1f}" y="{y}" width="{w:.1f}" height="32" rx="16" fill="{SURFACE}" stroke="{BORDER}"/>'
        f'<circle cx="{x + 15:.1f}" cy="{y + 16}" r="3" fill="{ACCENT}"/>'
        f'<text x="{x + 24:.1f}" y="{y + 21}" font-family="{MONO}" font-size="{fs}" fill="{TEXT}">{escape(label)}</text>'
    )


def skills():
    w = 900
    row_h = 56
    h = 40 + row_h * len(SKILLS)
    body = []
    for r, (group, items) in enumerate(SKILLS):
        y = 30 + r * row_h
        body.append(f'<text x="40" y="{y + 21}" font-family="{MONO}" font-size="13" letter-spacing="1.5" '
                    f'fill="{MUTED}">{escape(group.upper())}</text>')
        x = 300
        for it in items:
            cw, svg = chip(x, y, it)
            body.append(svg)
            x += cw + 12
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Technical skills">
  <title>Skills: {escape(', '.join(i for _, g in SKILLS for i in g))}</title>
  <rect width="{w}" height="{h}" rx="14" fill="{BG}"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="14" fill="none" stroke="{BORDER}"/>
  {"".join(body)}
</svg>
"""


def cover(idx, slug, title, subtitle):
    w, h = 600, 300
    uid = f"c{idx}"
    seeds = [
        (4, 6, 5, 8, 7, 9, 8, 10),
        (6, 5, 7, 6, 8, 9, 8, 10),
        (3, 4, 6, 5, 7, 8, 9, 10),
        (7, 5, 8, 6, 9, 7, 10, 8),
        (9, 10, 8, 7, 8, 6, 7, 5),
    ]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(title)} {escape(subtitle)}">
  <title>{escape(title)} | {escape(subtitle)}</title>
  {defs(uid)}
  <rect width="{w}" height="{h}" rx="12" fill="{BG}"/>
  <rect width="{w}" height="{h}" rx="12" fill="url(#{uid}-grid)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="12" fill="none" stroke="{BORDER}"/>
  <text x="36" y="56" font-family="{MONO}" font-size="13" letter-spacing="2" fill="{ACCENT}">PROJECT {idx + 1:02d}</text>
  <text x="36" y="104" font-family="{SANS}" font-size="36" font-weight="700" fill="{TEXT}">{escape(title)}</text>
  <text x="36" y="138" font-family="{SANS}" font-size="20" fill="{MUTED}">{escape(subtitle)}</text>
  {chart_motif(300, 262, 264, 90, uid, bars=8, seed=seeds[idx % len(seeds)])}
  <line x1="36" y1="262.5" x2="564" y2="262.5" stroke="{BORDER}"/>
</svg>
"""


def button(label, value):
    fs = 13
    lw = len(label) * fs * 0.62 + 24
    vw = len(value) * fs * 0.62 + 24
    w, h = lw + vw, 34
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="{h}" viewBox="0 0 {w:.0f} {h}" role="img" aria-label="{escape(label)}: {escape(value)}">
  <title>{escape(label)}</title>
  <rect x="0.5" y="0.5" width="{w-1:.1f}" height="{h-1}" rx="8" fill="{BG}" stroke="{BORDER}"/>
  <path d="M8 0.5H{lw:.1f}V{h-0.5}H8A7.5 7.5 0 0 1 0.5 {h-8}V8A7.5 7.5 0 0 1 8 0.5Z" fill="{SURFACE}"/>
  <text x="12" y="22" font-family="{MONO}" font-size="{fs}" fill="{ACCENT}">{escape(label)}</text>
  <text x="{lw + 12:.1f}" y="22" font-family="{MONO}" font-size="{fs}" fill="{TEXT}">{escape(value)}</text>
</svg>
"""


def divider():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="12" viewBox="0 0 1200 12" role="presentation">
  <defs><linearGradient id="d" x1="0" x2="1"><stop offset="0" stop-color="{ACCENT}" stop-opacity="0"/><stop offset="0.5" stop-color="{ACCENT}"/><stop offset="1" stop-color="{ACCENT_2}" stop-opacity="0"/></linearGradient></defs>
  <rect y="5" width="1200" height="2" rx="1" fill="url(#d)"/>
</svg>
"""


def main():
    (OUT / "projects").mkdir(parents=True, exist_ok=True)
    (OUT / "buttons").mkdir(parents=True, exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    (OUT / "skills.svg").write_text(skills())
    (OUT / "divider.svg").write_text(divider())
    for i, (slug, title, sub) in enumerate(PROJECTS):
        (OUT / "projects" / f"{slug}.svg").write_text(cover(i, slug, title, sub))
    for name, label, value in [
        ("linkedin", "LinkedIn", "Connect"),
        ("email", "Email", "Get in touch"),
        ("github", "GitHub", "@ahmedmohamed-de"),
    ]:
        (OUT / "buttons" / f"{name}.svg").write_text(button(label, value))
    print("assets written to", OUT)


if __name__ == "__main__":
    main()
