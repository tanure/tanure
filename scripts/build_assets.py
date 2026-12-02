"""Generate the SVG assets for the tanure/tanure profile README.

Usage: python3 build_assets.py <output_dir>
Palette and wording come from tanure.io.
"""
import pathlib
import sys
import textwrap
from xml.sax.saxutils import escape as esc

OUT = pathlib.Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

BG, CARD, BORDER = "#0A0A0B", "#0F0F10", "#1D1D20"
FG, MUTED = "#F4F4F5", "#A2A2A9"
LIME, SKY, VIOLET = "#D3FF33", "#0EA5E9", "#8B5CF6"
F = "Geist, Inter, 'Segoe UI', system-ui, -apple-system, 'Helvetica Neue', Arial, sans-serif"
MONO = "'Geist Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

DEFS = f"""
  <defs>
    <linearGradient id="tri" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{LIME}"/><stop offset="0.55" stop-color="{SKY}"/><stop offset="1" stop-color="{VIOLET}"/>
    </linearGradient>
    <linearGradient id="fade" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="{LIME}"/><stop offset="0.5" stop-color="{SKY}" stop-opacity="0.6"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/>
    </linearGradient>
  </defs>"""


def svg(name, w, h, body, label):
    doc = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{esc(label)}">\n  <title>{esc(label)}</title>{DEFS}\n{body}\n</svg>\n'
    )
    (OUT / name).write_text(doc, encoding="utf-8")


def text(x, y, s, size, fill=FG, weight=400, spacing=0, family=F, anchor="start", extra=""):
    return (
        f'<text x="{x}" y="{y}" fill="{fill}" font-family="{family}" font-size="{size}" '
        f'font-weight="{weight}" letter-spacing="{spacing}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'
    )


def para(x, y, s, size, chars, fill=MUTED, lh=1.5):
    out = []
    for i, line in enumerate(textwrap.wrap(s, chars)):
        out.append(text(x, y + i * size * lh, line, size, fill))
    return "\n".join(out)


def card(w, h, accent, inner):
    return f"""  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>
  <clipPath id="c"><rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="14"/></clipPath>
  <g clip-path="url(#c)">
    <rect width="{w}" height="5" fill="{accent}"/>
    <circle cx="{w - 20}" cy="-10" r="130" fill="{accent}" fill-opacity="0.09"/>
  </g>
{inner}"""


# ---------------------------------------------------------------- banner
W, H = 1200, 440
nodes = [(858, 128, LIME), (985, 84, SKY), (1104, 164, VIOLET), (1004, 224, LIME), (1078, 318, SKY), (906, 326, VIOLET)]
edges = [(0, 1), (1, 2), (2, 3), (3, 0), (3, 4), (4, 5), (5, 3), (2, 4), (0, 5), (1, 3)]
motif = "".join(
    f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="url(#tri)" stroke-opacity="0.55" stroke-width="1.6"/>'
    for a, b in edges
)
motif += "".join(
    f'<circle class="pulse p{i % 3}" cx="{x}" cy="{y}" r="9" fill="{c}"/>'
    f'<circle cx="{x}" cy="{y}" r="{12 if i == 3 else 8}" fill="{c if i == 3 else BG}" stroke="{c}" stroke-width="2.5"/>'
    for i, (x, y, c) in enumerate(nodes)
)
banner = f"""  <style>
    .pulse {{ animation: pulse 4.5s ease-in-out infinite; transform-box: fill-box; transform-origin: center; }}
    .p1 {{ animation-delay: 1.5s; }} .p2 {{ animation-delay: 3s; }}
    @keyframes pulse {{ 0%, 100% {{ opacity: .4; transform: scale(1); }} 50% {{ opacity: 0; transform: scale(3); }} }}
    @media (prefers-reduced-motion: reduce) {{ .pulse {{ animation: none; opacity: 0; }} }}
  </style>
  <defs>
    <radialGradient id="g1" cx="0.82" cy="0.3" r="0.45"><stop offset="0" stop-color="{LIME}" stop-opacity="0.20"/><stop offset="1" stop-color="{LIME}" stop-opacity="0"/></radialGradient>
    <radialGradient id="g2" cx="0.95" cy="0.95" r="0.5"><stop offset="0" stop-color="{VIOLET}" stop-opacity="0.34"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
    <radialGradient id="g3" cx="0.55" cy="1.1" r="0.5"><stop offset="0" stop-color="{SKY}" stop-opacity="0.22"/><stop offset="1" stop-color="{SKY}" stop-opacity="0"/></radialGradient>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="{FG}" stroke-opacity="0.05"/></pattern>
    <clipPath id="frame"><rect width="{W}" height="{H}" rx="20"/></clipPath>
  </defs>
  <g clip-path="url(#frame)">
    <rect width="{W}" height="{H}" fill="{BG}"/>
    <rect width="{W}" height="{H}" fill="url(#grid)"/>
    <rect width="{W}" height="{H}" fill="url(#g2)"/>
    <rect width="{W}" height="{H}" fill="url(#g3)"/>
    <rect width="{W}" height="{H}" fill="url(#g1)"/>
    {motif}
    <rect x="72" y="70" width="252" height="34" rx="17" fill="{LIME}" fill-opacity="0.08" stroke="{LIME}" stroke-opacity="0.5"/>
    <circle cx="92" cy="87" r="4" fill="{LIME}"/>
    {text(106, 92.5, "HIGH-END ENGINEERING", 13, LIME, 700, 2.6)}
    {text(68, 196, "Albert Tanure", 86, FG, 800, -2.5)}
    <text x="72" y="256" fill="{FG}" font-family="{F}" font-size="31" font-weight="600" letter-spacing="-0.3">Engineering <tspan fill="{LIME}" font-weight="800">scalable</tspan> futures with Cloud Native &amp; AI.</text>
    <rect x="72" y="290" width="120" height="4" rx="2" fill="url(#tri)"/>
    {text(72, 340, "Senior Cloud Solutions Architect at Microsoft", 22, FG, 500)}
    {text(72, 376, "7× MICROSOFT MVP   ·   DOCKER CAPTAIN   ·   AUTHOR   ·   MENTOR", 14, MUTED, 600, 2.4)}
    <rect y="{H - 6}" width="{W}" height="6" fill="url(#tri)"/>
  </g>"""
svg("banner.svg", W, H, banner, "Albert Tanure. Engineering scalable futures with Cloud Native and AI. Senior Cloud Solutions Architect at Microsoft, 7x Microsoft MVP, Docker Captain, author and mentor.")

# ---------------------------------------------------------------- buttons
for name, label, primary in [
    ("call", "BOOK A STRATEGY CALL", True),
    ("website", "TANURE.IO", False),
    ("linkedin", "LINKEDIN", False),
    ("youtube", "YOUTUBE", False),
    ("codefc", "CODE FC", False),
    ("x", "X", False),
]:
    w = max(70, int(len(label) * 11.2 + 44))
    fill, stroke, col = (LIME, LIME, BG) if primary else (BG, LIME, FG)
    svg(
        f"btn-{name}.svg", w, 40,
        f'  <rect x="0.75" y="0.75" width="{w - 1.5}" height="38.5" rx="6" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>\n  '
        + text(w / 2, 25.5, label, 13, col, 700, 2, anchor="middle"),
        label,
    )

# ---------------------------------------------------------------- stats
for name, big, small, color in [
    ("years", "20+", "YEARS EXPERIENCE", LIME),
    ("mvp", "7×", "MICROSOFT MVP", SKY),
    ("docker", "Captain", "DOCKER", VIOLET),
    ("mentored", "+1,000", "PROFESSIONALS MENTORED", "url(#tri)"),
]:
    w, h = 290, 160
    acc = LIME if color.startswith("url") else color
    inner = "  " + text(w / 2, 92, big, 54, color, 800, -1.5, anchor="middle") + "\n  " + text(w / 2, 128, small, 13, MUTED, 600, 2.2, anchor="middle")
    svg(f"stat-{name}.svg", w, h, card(w, h, color if not color.startswith("url") else "url(#tri)", inner).replace(f'fill="url(#tri)" fill-opacity="0.09"', f'fill="{acc}" fill-opacity="0.09"'), f"{big} {small.title()}")

# ---------------------------------------------------------------- section headers
for num, label in [("01", "WHAT I DO"), ("02", "TECHNICAL LITERATURE"), ("03", "CURRENT FOCUS"), ("04", "TOOLBOX"), ("05", "CERTIFICATIONS")]:
    w, h = 1200, 64
    lx = 96 + len(label) * 19.5 + 28
    body = f"""  <rect width="{w}" height="{h}" rx="12" fill="{BG}"/>
  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="12" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
  <rect x="0" y="14" width="5" height="36" rx="2.5" fill="{LIME}"/>
  {text(28, 40, num, 20, LIME, 700, 1, MONO)}
  {text(72, 40, "/", 20, BORDER.replace("1D1D20", "3A3A40"), 400)}
  {text(96, 40, label, 20, FG, 800, 5)}
  <rect x="{lx:.0f}" y="31" width="{w - lx - 28:.0f}" height="2" rx="1" fill="url(#fade)"/>"""
    svg(f"section-{num}.svg", w, h, body, label.title())

# ---------------------------------------------------------------- pillars
ICONS = {
    "ai": '<path d="M24 6l4.5 13.5L42 24l-13.5 4.5L24 42l-4.5-13.5L6 24l13.5-4.5z" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round"/>',
    "cloud": '<path d="M14 36h20a9 9 0 0 0 1.5-17.9A12 12 0 0 0 12.4 21 7.6 7.6 0 0 0 14 36z" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round"/>',
    "advisory": '<path d="M8 38V10M8 38h32M14 30l8-9 7 5 10-13" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>',
    "book": '<path d="M8 10h12a5 5 0 0 1 5 5v24a4 4 0 0 0-4-4H8zM42 10H30a5 5 0 0 0-5 5v24a4 4 0 0 1 4-4h13z" fill="none" stroke="{c}" stroke-width="2.6" stroke-linejoin="round"/>',
}


def tags(x, y, items, color):
    out, cx = [], x
    for t in items:
        w = len(t) * 7.4 + 22
        out.append(f'<rect x="{cx}" y="{y}" width="{w:.0f}" height="24" rx="4" fill="{color}" fill-opacity="0.10" stroke="{color}" stroke-opacity="0.35"/>')
        out.append(text(cx + w / 2, y + 16.5, t, 11, color, 700, 1.2, anchor="middle"))
        cx += w + 8
    return "\n  ".join(out)


def tile(name, color, icon, eyebrow, title, body, tag_items, cta, label):
    w, h = 392, 330
    inner = f"""  <g transform="translate(28 34)">{ICONS[icon].format(c=color)}</g>
  {text(w - 28, 62, eyebrow, 12, color, 700, 2, anchor="end")}
  {text(28, 124, title, 23, FG, 800, -0.3)}
  {para(28, 160, body, 15.5, 45)}
  {tags(28, 252, tag_items, color)}
  {text(28, 304, cta, 12.5, color, 700, 2)}"""
    svg(name, w, h, card(w, h, color, inner), label)


tile("pillar-ai.svg", LIME, "ai", "01", "AI Migration & Strategy",
     "From legacy code refactoring with LLMs to GenAI in production workflows. Helping companies make the AI transition responsibly.",
     ["GENAI", "AGENTS", "SPEC-DRIVEN"], "AI STRATEGY  →", "AI Migration and Strategy")
tile("pillar-cloud.svg", SKY, "cloud", "02", "Cloud Native Excellence",
     "High-scale architecture, Kubernetes optimization and FinOps. Cloud infrastructure that is fast and also cost-effective.",
     ["KUBERNETES", "AZURE", "FINOPS"], "CLOUD SERVICES  →", "Cloud Native Excellence")
tile("pillar-advisory.svg", VIOLET, "advisory", "03", "Tech Executive Advisory",
     "Strategic mentorship for engineering leaders, and architecture reviews that catch million-dollar mistakes before they happen.",
     ["MENTORSHIP", "REVIEWS", "LEADERSHIP"], "ADVISORY  →", "Tech Executive Advisory")

tile("book-aspnet.svg", VIOLET, "book", "PACKT · JAN 2025", "ASP.NET Core 9 Essentials",
     "Razor Pages, Blazor and MVC for cloud-ready web apps, from fundamentals to middleware, security and cloud-native practices.",
     ["C#", ".NET 9", "BLAZOR", "MVC"], "GET THE BOOK  →", "ASP.NET Core 9 Essentials, published by Packt, January 2025")
tile("book-cloudnative.svg", SKY, "book", "CLOUD & DEVOPS", "Jornada Cloud Native",
     "A roadmap for architects moving monoliths to distributed systems: Kubernetes, FinOps and resilience patterns at global scale.",
     ["KUBERNETES", "DOCKER", "FINOPS"], "GET THE BOOK  →", "Jornada Cloud Native")
tile("book-sdd.svg", LIME, "book", "FREE E-BOOK", "Spec Driven Development",
     "Stop vibe coding. A structured method where specifications become the source of truth for AI-assisted delivery.",
     ["SDD", "AI-ASSISTED", "SPEC KIT"], "READ FREE  →", "Spec Driven Development, free e-book")

# ---------------------------------------------------------------- current focus
for i, (title, body, color) in enumerate([
    ("Spec-driven development", "GitHub Spec Kit and Copilot, and what it takes to make them work for a whole team.", LIME),
    ("Agentic AI in delivery", "Agents as working members of an engineering team, with the guardrails that requires.", SKY),
    ("Docker and AI agents", "Running agent workloads in containers, safely and repeatably.", VIOLET),
    ("LLMs in existing applications", "Bringing models into systems that already run in production, with Microsoft Foundry.", LIME),
], 1):
    w, h = 592, 150
    inner = f"""  {text(28, 66, f"0{i}", 34, color, 800, 0, MONO)}
  {text(96, 58, title, 22, FG, 800, -0.2)}
  {para(96, 88, body, 15.5, 58)}"""
    body_svg = card(w, h, color, inner).replace(f'<rect width="{w}" height="5" fill="{color}"/>', f'<rect width="5" height="{h}" fill="{color}"/>')
    svg(f"focus-{i}.svg", w, h, body_svg, title)

# ---------------------------------------------------------------- toolbox
rows = [
    ("LANGUAGES", [("C#", "#A179DC"), (".NET", "#7C5CFF"), ("TypeScript", "#3178C6"), ("Python", "#FFD43B"), ("Go", "#00ADD8")]),
    ("CLOUD & PLATFORM", [("Azure", "#0078D4"), ("Kubernetes", "#5B8DEF"), ("Docker", "#2496ED"), ("Linux", "#FCC624"), ("Git", "#F05032")]),
    ("BACKEND & DATA", [("Node.js", "#5FA04E"), ("FastAPI", "#00B8A3"), ("GraphQL", "#E10098"), ("PostgreSQL", "#6C8CFF"), ("MongoDB", "#47A248")]),
    ("AI ENGINEERING", [("GitHub Copilot", FG), ("Spec Kit", LIME), ("MCP", "#F59E0B"), ("Microsoft Foundry", SKY), ("AI agents", VIOLET)]),
]
w, h = 1200, 36 + len(rows) * 62 + 14
parts = [f'  <rect x="0.75" y="0.75" width="{w - 1.5}" height="{h - 1.5}" rx="14" fill="{CARD}" stroke="{BORDER}" stroke-width="1.5"/>']
for r, (label, items) in enumerate(rows):
    y = 30 + r * 62
    parts.append("  " + text(32, y + 27, label, 13, MUTED, 700, 2.4))
    if r:
        parts.append(f'  <rect x="32" y="{y - 10}" width="{w - 64}" height="1" fill="{BORDER}"/>')
    cx = 250
    for t, c in items:
        pw = len(t) * 10.3 + 54
        parts.append(f'  <rect x="{cx}" y="{y}" width="{pw:.0f}" height="42" rx="21" fill="{c}" fill-opacity="0.10" stroke="{c}" stroke-opacity="0.55" stroke-width="1.5"/>')
        parts.append(f'  <circle cx="{cx + 22}" cy="{y + 21}" r="6" fill="{c}"/>')
        parts.append("  " + text(cx + 38, y + 27, t, 16, FG, 600))
        cx += pw + 14
svg("toolbox.svg", w, h, "\n".join(parts), "Toolbox: " + "; ".join(f"{l.title()}: " + ", ".join(t for t, _ in it) for l, it in rows))

# ---------------------------------------------------------------- call to action
w, h = 1200, 300
cta = f"""  <defs>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.6" fill="{BG}" fill-opacity="0.16"/></pattern>
    <clipPath id="f"><rect width="{w}" height="{h}" rx="20"/></clipPath>
  </defs>
  <g clip-path="url(#f)">
    <rect width="{w}" height="{h}" fill="{LIME}"/>
    <rect width="{w}" height="{h}" fill="url(#dots)"/>
    <circle cx="1120" cy="20" r="210" fill="{SKY}" fill-opacity="0.35"/>
    <circle cx="1210" cy="290" r="170" fill="{VIOLET}" fill-opacity="0.45"/>
    {text(72, 78, "LET'S WORK TOGETHER", 14, BG, 800, 3)}
    {text(70, 142, "Ready to modernize your architecture?", 50, BG, 800, -1.5)}
    {text(72, 184, "Let's talk about how to take your systems to the next level.", 21, "#26280F", 500)}
    <rect x="72" y="214" width="350" height="52" rx="6" fill="{BG}"/>
    {text(247, 246.5, "SCHEDULE AN ADVISORY CALL  →", 14, LIME, 700, 2, anchor="middle")}
    {text(446, 246, "30-min strategy session · No commitment required", 15.5, "#26280F", 600)}
  </g>"""
svg("cta.svg", w, h, cta, "Ready to modernize your architecture? Schedule a 30-minute advisory call.")

print("\n".join(sorted(p.name for p in OUT.iterdir())))
