"""Genera las imágenes SVG animadas del README.

Uso:  python scripts/generar_svgs.py
Los textos están en la sección CONFIG; edítalos y vuelve a ejecutar.
"""
import math
import random
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

# ----------------------------- CONFIG ---------------------------------------
NAME = "BENJAMIN"
SUBTITLE = "SYSTEMS ENGINEERING STUDENT"
TAGLINE = "building things to understand how they work"

# Glitch del nombre: ciclo en segundos y ráfagas (inicio %, duración %)
GLITCH_CYCLE = 8
GLITCH_BURSTS = [(14, 1.0), (38, 2.2), (44, 0.8), (63, 1.2), (82, 2.4), (90, 1.0)]

MESSAGE = [  # (texto, color)
    ("Hi, I'm Benjamin.", "#ffffff"),
    ("I study Systems Engineering and like taking things", "#d6defa"),
    ("apart to see how they work: games, simulators, web apps.", "#d6defa"),
    ("Lately: research on open-weight LLMs that fix real bugs.", "#d6defa"),
    ("Off the keyboard: science, psychology, and music,", "#d6defa"),
    ("which I listen to constantly and also play.", "#d6defa"),
    ("I also like understanding the people I meet.", "#d6defa"),
    ("Still curious. Over and out.", "#8fd8ff"),
]

# Enlaces (botones bajo la transmisión): (texto, url)
LINKS = [
    ("LINKEDIN", "https://www.linkedin.com/in/jhonatan-benjamin-mamani-c%C3%A9spedes-5260b3413/"),
    ("EMAIL", "mailto:jmamanices@unsa.edu.pe"),
]

# Constelaciones: nombre latino, subtítulo, posición del nombre,
# estrellas {id: (x, y, brillo, etiqueta, lado de la etiqueta)}, líneas
CONSTELLATIONS = [
    ("Codex", "the languages", (120, 300), {
        "java": (110, 150, 3.2, "Java", "r"), "cpp": (205, 100, 2.6, "C++", "r"),
        "py": (300, 165, 3.4, "Python", "r"), "ts": (400, 112, 2.8, "TypeScript", "r"),
        "st": (250, 245, 1.9, "Smalltalk", "r")},
        [("java", "cpp"), ("cpp", "py"), ("py", "ts"), ("py", "st"), ("st", "java")]),
    ("Rete", "the web", (620, 250), {
        "html": (610, 190, 2.4, "HTML & CSS", "l"), "ng": (720, 130, 2.6, "Angular", "r"),
        "dj": (820, 185, 3.0, "Django", "r"), "rest": (905, 105, 2.0, "REST APIs", "l")},
        [("html", "ng"), ("ng", "dj"), ("dj", "rest"), ("html", "dj")]),
    ("Instrumenta", "the tools", (110, 470), {
        "git": (110, 405, 2.8, "Git", "r"), "gh": (205, 350, 2.4, "GitHub", "r"),
        "tex": (320, 415, 2.0, "LaTeX", "r"), "vsc": (400, 345, 1.8, "VS Code", "r")},
        [("git", "gh"), ("gh", "tex"), ("tex", "git"), ("gh", "vsc")]),
    ("Fabrica", "the things I build with", (600, 470), {
        "unity": (600, 405, 3.0, "Unity", "r"), "blender": (705, 345, 2.8, "Blender", "r"),
        "games": (815, 410, 2.6, "Game dev", "r"), "sims": (905, 345, 2.0, "Simulations", "l")},
        [("unity", "blender"), ("blender", "games"), ("games", "sims"), ("unity", "games")]),
    ("Scientia", "the sciences", (110, 680), {
        "astro": (110, 560, 3.4, "Astronomy", "r"), "phys": (200, 625, 2.6, "Physics", "r"),
        "bio": (285, 550, 2.8, "Biology", "r"), "math": (375, 620, 2.0, "Math", "r"),
        "ai": (440, 545, 3.0, "AI", "r")},
        [("astro", "phys"), ("phys", "bio"), ("bio", "math"), ("math", "ai"), ("bio", "ai")]),
    ("Anima", "the human side", (600, 680), {
        "psy": (600, 560, 3.2, "Psychology", "r"), "music": (690, 625, 2.4, "Music", "r"),
        "people": (790, 555, 2.8, "Understanding people", "r"),
        "learn": (905, 625, 2.6, "Learning", "l")},
        [("psy", "music"), ("music", "people"), ("people", "learn"), ("psy", "people")]),
]

QUOTE = "“For small creatures such as we the vastness is bearable only through love.”"
AUTHOR = "CARL SAGAN, CONTACT"
# ---------------------------------------------------------------------------

SANS = "'Segoe UI', 'Helvetica Neue', Arial, sans-serif"
MONO = "Consolas, 'Courier New', Menlo, monospace"
SERIF = "Georgia, 'Times New Roman', serif"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def stars(rng, w, h, n, bright=1.0, area=None):
    out = []
    cols = ["#ffffff", "#ffffff", "#dbe8ff", "#fff1d6"]
    for _ in range(n):
        if area:
            x, y = area(rng)
        else:
            x, y = rng.uniform(0, w), rng.uniform(0, h)
        r = rng.choice([0.4, 0.5, 0.6, 0.8, 1.0, 1.3, 1.7])
        op = min(1, rng.uniform(0.25, 1) * bright)
        c = rng.choice(cols)
        if r >= 0.8 and rng.random() < 0.45:
            cls = rng.choice(["tw1", "tw2", "tw3"])
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" opacity="{op:.2f}" '
                       f'class="{cls}" style="animation-delay:-{rng.uniform(0, 5):.1f}s"/>')
        else:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" opacity="{op:.2f}"/>')
    return "\n".join(out)


BASE_CSS = """
.tw1{animation:tw 3s ease-in-out infinite}.tw2{animation:tw 4.5s ease-in-out infinite}
.tw3{animation:tw 6.5s ease-in-out infinite}
@keyframes tw{0%,100%{opacity:.2}50%{opacity:1}}
.blink{animation:blink 1.1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
"""

BASE_DEFS = """
<radialGradient id="space" cx="35%" cy="30%" r="95%">
  <stop offset="0" stop-color="#0c0b1d"/><stop offset=".5" stop-color="#05050d"/><stop offset="1" stop-color="#010103"/>
</radialGradient>
<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%">
  <feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<linearGradient id="streak" x1="0" y1="0" x2="-130" y2="-40" gradientUnits="userSpaceOnUse">
  <stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
</linearGradient>
"""


def shooting(name, x0, y0, x1, y1, dur, delay, width=1.8):
    css = (f".{name}{{animation:{name} {dur}s linear infinite;animation-delay:{delay}s;opacity:0}}"
           f"@keyframes {name}{{0%{{transform:translate({x0}px,{y0}px);opacity:0}}1.5%{{opacity:1}}"
           f"8%{{transform:translate({x1}px,{y1}px);opacity:0}}100%{{transform:translate({x1}px,{y1}px);opacity:0}}}}")
    el = (f'<g class="{name}"><line x1="0" y1="0" x2="-130" y2="-40" stroke="url(#streak)" '
          f'stroke-width="{width}" stroke-linecap="round"/></g>')
    return css, el


def svg(w, h, defs, css, body, title):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{esc(title)}</title>
<defs>{BASE_DEFS}{defs}
<clipPath id="card"><rect width="{w}" height="{h}" rx="16"/></clipPath>
</defs>
<style>{BASE_CSS}{css}</style>
<g clip-path="url(#card)">
<rect width="{w}" height="{h}" fill="url(#space)"/>
{body}
</g>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="15.5" fill="none" stroke="#ffffff" stroke-opacity=".12" stroke-width="1.5"/>
</svg>"""


def typing(n, start, dt, cycle, cw):
    times = [0, start] + [start + (k + 1) * dt for k in range(n)]
    vals = [0, 0] + [(k + 1) * cw for k in range(n)]
    vals[-1] += 80  # margen para fuentes más anchas y el cursor
    return ";".join(f"{t / cycle:.4f}" for t in times), ";".join(f"{v:.1f}" for v in vals)


# ============================== HEADER (Júpiter) ============================
def header():
    rng = random.Random(3)
    W, H = 1000, 340
    cx, cy, R = 835, 175, 140
    L = 320  # periodo horizontal de los detalles de las bandas

    # bandas de norte a sur: (alto relativo, color, velocidad en s, tono de remolinos)
    bands = [
        (0.10, "#5e4c40", 60, "#7a6656"), (0.09, "#9c7a5c", 44, "#b89878"),
        (0.10, "#e9dcc2", 38, "#fff4de"), (0.13, "#a35d38", 26, "#7e3f22"),
        (0.16, "#f1e6d0", 20, "#d9c2a0"), (0.13, "#9a5634", 28, "#c47a50"),
        (0.12, "#e6d2b0", 34, "#fff0d4"), (0.08, "#b08058", 46, "#8a5e3e"),
        (0.09, "#6a5444", 62, "#857060"),
    ]
    total = sum(b[0] for b in bands)
    y = cy - R
    band_svg = []
    css = []
    for i, (hrel, col, dur, swirl) in enumerate(bands):
        bh = 2 * R * hrel / total
        band_svg.append(f'<rect x="{cx - R - 5}" y="{y:.1f}" width="{2 * R + 10}" height="{bh + 1:.1f}" fill="{col}"/>')
        feats = []
        for _ in range(int(bh / 3) + 4):
            fx = rng.uniform(0, L)
            fy = rng.uniform(y + 1, y + bh - 1)
            rx = rng.uniform(6, 34)
            ry = rng.uniform(0.8, min(4, bh / 3))
            op = rng.uniform(.25, .6)
            for off in (0, L):
                feats.append(f'<ellipse cx="{cx - R + fx + off:.1f}" cy="{fy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" '
                             f'fill="{swirl}" opacity="{op:.2f}"/>')
        if i == 6:  # Gran Mancha Roja en la zona tropical sur
            gy = y + bh * 0.45
            for off in (0, L):
                gx = cx - R + 90 + off
                feats.append(f'<ellipse cx="{gx}" cy="{gy:.1f}" rx="27" ry="14" fill="#f3d3b0"/>'
                             f'<ellipse cx="{gx}" cy="{gy:.1f}" rx="22" ry="11" fill="#c2532f"/>'
                             f'<ellipse cx="{gx - 3}" cy="{gy - 1:.1f}" rx="12" ry="5.5" fill="#d9774c" opacity=".8"/>')
        band_svg.append(f'<g class="b{i}">{"".join(feats)}</g>')
        css.append(f".b{i}{{animation:drift {dur}s linear infinite}}")
        y += bh
    css.append(f"@keyframes drift{{from{{transform:translateX(0)}}to{{transform:translateX(-{L}px)}}}}")

    # Lunas galileanas: periodos en resonancia 1:2:4 (Io, Europa, Ganímedes) y Calisto
    moons = [("Io", 178, 8, 4.5, "#f0d75e", 7), ("Europa", 212, 10, 4.0, "#efe9dd", 14),
             ("Ganymede", 252, 12, 6.0, "#bfb19c", 28), ("Callisto", 305, 15, 5.5, "#857a6c", 65)]
    back, front = [], []
    for name, rx, ry, r, col, dur in moons:
        path = (f"M {cx - rx} {cy} A {rx} {ry} 0 1 0 {cx + rx} {cy} "
                f"A {rx} {ry} 0 1 0 {cx - rx} {cy}")
        m = (f'<circle r="{r}" fill="{col}"><animateMotion dur="{dur}s" repeatCount="indefinite" path="{path}"/></circle>')
        back.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#ffffff" stroke-opacity=".05"/>')
        back.append(m)
        front.append(m)

    n = len(TAGLINE)
    cw = 15 * 0.6
    cycle = 10.0
    kt, vs = typing(n, 1.0, 0.055, cycle, cw)
    s1c, s1 = shooting("sa", 120, 10, 470, 120, 11, 2)
    s2c, s2 = shooting("sb", 420, -20, 700, 70, 15, 7, 1.3)

    defs = f"""
<clipPath id="jclip"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath>
<filter id="jsoft" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="1.6"/></filter>
<clipPath id="fronthalf"><rect x="0" y="{cy}" width="{W}" height="{H}"/></clipPath>
<radialGradient id="limb" cx="50%" cy="50%" r="50%">
  <stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset=".88" stop-color="#000" stop-opacity=".35"/>
  <stop offset="1" stop-color="#000" stop-opacity=".8"/>
</radialGradient>
<linearGradient id="terminator" x1="0" y1="0" x2="1" y2=".35">
  <stop offset=".45" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".75"/>
</linearGradient>
<linearGradient id="namefill" x1="0" x2="0" y1="0" y2="1">
  <stop offset="0" stop-color="#ffffff"/><stop offset="1" stop-color="#ffd9a8"/>
</linearGradient>
<clipPath id="gs1">
  <rect x="0" y="92" width="700" height="60"><animate attributeName="y" values="92;118;100;131;92" dur=".4s" calcMode="discrete" repeatCount="indefinite"/>
  <animate attributeName="height" values="60;12;20;9;60" dur=".4s" calcMode="discrete" repeatCount="indefinite"/></rect>
</clipPath>
<clipPath id="gs2">
  <rect x="0" y="92" width="700" height="60"><animate attributeName="y" values="124;96;138;108;92" dur=".33s" calcMode="discrete" repeatCount="indefinite"/>
  <animate attributeName="height" values="14;18;10;22;60" dur=".33s" calcMode="discrete" repeatCount="indefinite"/></rect>
</clipPath>
<clipPath id="gs3">
  <rect x="0" y="110" width="700" height="8"><animate attributeName="y" values="110;127;101;139" dur=".27s" calcMode="discrete" repeatCount="indefinite"/></rect>
</clipPath>
<clipPath id="type"><rect x="58" y="214" height="32" width="0">
  <animate attributeName="width" values="{vs}" keyTimes="{kt}" dur="{cycle}s" calcMode="discrete" repeatCount="indefinite"/>
</rect></clipPath>
"""
    body = f"""
<ellipse cx="430" cy="70" rx="60" ry="14" fill="#8a7dff" opacity=".22" filter="url(#soft)" transform="rotate(-20 430 70)"/>
<ellipse cx="430" cy="70" rx="12" ry="3" fill="#d9d4ff" opacity=".5" filter="url(#soft)" transform="rotate(-20 430 70)"/>
{stars(rng, W, H, 190)}
{s1}{s2}

<g font-family="{MONO}" font-size="11.5" letter-spacing="1.5">
  <circle cx="40" cy="36" r="3.5" fill="#ff4d4d" class="blink"/>
  <text x="52" y="40" fill="#ffffff" opacity=".85">LIVE  /  OBSERVING JUPITER</text>
  <text x="40" y="312" fill="#8fd8ff" opacity=".75">5.2 AU FROM THE SUN  /  IO · EUROPA · GANYMEDE · CALLISTO</text>
</g>

<circle cx="{cx}" cy="{cy}" r="{R + 14}" fill="#e8a970" opacity=".18" filter="url(#blur)"/>
{''.join(back)}
<g clip-path="url(#jclip)">
  <g filter="url(#jsoft)">{''.join(band_svg)}</g>
  <circle cx="{cx}" cy="{cy}" r="{R}" fill="url(#limb)"/>
  <rect x="{cx - R}" y="{cy - R}" width="{2 * R}" height="{2 * R}" fill="url(#terminator)"/>
</g>
<g clip-path="url(#fronthalf)">{''.join(front)}</g>

<g font-family="{SANS}" font-size="72" font-weight="800" letter-spacing="12">
  <text x="56" y="150" fill="url(#namefill)" class="gbase">{esc(NAME)}</text>
  <g clip-path="url(#gs1)"><text x="56" y="150" fill="#ff3b6b" class="gr" style="mix-blend-mode:screen">{esc(NAME)}</text></g>
  <g clip-path="url(#gs2)"><text x="56" y="150" fill="#3be8ff" class="gc" style="mix-blend-mode:screen">{esc(NAME)}</text></g>
  <g clip-path="url(#gs3)"><text x="56" y="150" fill="#ffffff" class="gs">{esc(NAME)}</text></g>
</g>
<text x="60" y="190" font-family="{MONO}" font-size="15" letter-spacing="4" fill="#8fd8ff">{esc(SUBTITLE)}</text>
<g clip-path="url(#type)">
  <text x="60" y="236" font-family="{MONO}" font-size="15" fill="#c9cfe8">{esc(TAGLINE)}<tspan class="blink" fill="#ffffff">_</tspan></text>
</g>
"""
    # Glitch: ráfagas (inicio %, duración %) dentro de un ciclo de GLITCH_CYCLE segundos
    grng = random.Random(42)

    def glitch_kf(name, base, state):
        frames = {0: base}
        for start, length in GLITCH_BURSTS:
            n = max(2, round(length / 0.35))
            for j in range(n):
                frames[round(start + j * length / n, 2)] = state(grng)
            frames[round(start + length, 2)] = base
        frames[100] = base
        body = "".join(f"{p}%{{{v}}}" for p, v in sorted(frames.items()))
        return f".{name}{{animation:{name} {GLITCH_CYCLE}s steps(1) infinite}}@keyframes {name}{{{body}}}\n"

    def shift(lo, hi, dy=0):
        return lambda r: f"transform:translate({r.choice([-1, 1]) * r.uniform(lo, hi):.1f}px,{r.uniform(-dy, dy):.1f}px)"

    glitch = ".gr,.gc,.gs{opacity:0}\n"
    glitch += glitch_kf("gbase", "transform:none", shift(1, 4, 1))
    glitch += glitch_kf("gr", "opacity:0;transform:none", lambda r: "opacity:.9;" + shift(4, 9)(r))
    glitch += glitch_kf("gc", "opacity:0;transform:none", lambda r: "opacity:.9;" + shift(4, 9)(r))
    glitch += glitch_kf("gs", "opacity:0;transform:none",
                        lambda r: ("opacity:1;" + shift(8, 16)(r)) if r.random() < .6 else "opacity:0;transform:none")
    (OUT / "header.svg").write_text(svg(W, H, defs, "".join(css) + s1c + s2c + glitch, body, f"{NAME} — {SUBTITLE}"), encoding="utf-8")


# ============================== TRANSMISIÓN =================================
def transmission():
    rng = random.Random(9)
    W, H = 1000, 440
    # forma de onda periódica (se repite cada P píxeles para que el bucle no se note)
    P, wx0, wy, amp = 250, 40, 105, 26
    noise = [rng.uniform(-1, 1) for _ in range(P // 5)]
    pts = []
    for x in range(0, 5 * P + 1, 5):
        k = (x % P) // 5
        v = (math.sin(x / P * 2 * math.pi * 3) * .55 + math.sin(x / P * 2 * math.pi * 7) * .25 + noise[k] * .35)
        pts.append(f"{wx0 + x},{wy + v * amp:.1f}")
    wave = "M " + " L ".join(pts)

    cw, dt, x0, y0, lh = 9.0, 0.045, 260, 192, 30
    t = 0.8
    plans = []
    for i, (txt, col) in enumerate(MESSAGE):
        plans.append((i, txt, col, t))
        t += len(txt) * dt + 0.45
    end = t
    cycle = end + 7
    clips, lines = [], []
    for i, txt, col, start in plans:
        kt, vs = typing(len(txt), start, dt, cycle, cw)
        y = y0 + i * lh
        clips.append(f'<clipPath id="m{i}"><rect x="{x0 - 2}" y="{y - 20}" height="{lh}" width="0">'
                     f'<animate attributeName="width" values="{vs}" keyTimes="{kt}" dur="{cycle:.2f}s" '
                     f'calcMode="discrete" repeatCount="indefinite"/></rect></clipPath>')
        cursor = '<tspan class="blink" fill="#ffffff">_</tspan>' if i == len(plans) - 1 else ""
        weight = ' font-weight="700"' if i == 0 else ""
        lines.append(f'<text x="{x0}" y="{y}" fill="{col}"{weight} clip-path="url(#m{i})">{esc(txt)}{cursor}</text>')

    # analizador de espectro
    bars = []
    for i in range(18):
        bx = 800 + i * 9
        h = rng.uniform(20, 60)
        d = rng.uniform(.6, 1.6)
        bars.append(f'<rect x="{bx}" y="{340 - h:.0f}" width="5" height="{h:.0f}" fill="#8fd8ff" '
                    f'class="bar" style="animation-duration:{d:.2f}s;animation-delay:-{rng.uniform(0, 1):.2f}s"/>')

    # antena parabólica
    dx, dy = 130, 290
    dish = f"""
<g>
  <path d="M {dx - 6} {dy} L {dx - 26} {dy + 70} M {dx + 6} {dy} L {dx + 26} {dy + 70} M {dx - 18} {dy + 40} L {dx + 18} {dy + 40}"
        stroke="#6f7aa8" stroke-width="3" fill="none"/>
  <rect x="{dx - 40}" y="{dy + 68}" width="80" height="5" rx="2" fill="#3c4470"/>
  <g>
    <animateTransform attributeName="transform" type="rotate" values="-6 {dx} {dy};4 {dx} {dy};-6 {dx} {dy}" dur="12s" repeatCount="indefinite"/>
    <g transform="rotate(-35 {dx} {dy})">
      <path d="M {dx - 62} {dy - 40} Q {dx} {dy + 28} {dx + 62} {dy - 40} Z" fill="#dfe4f5"/>
      <path d="M {dx - 62} {dy - 40} Q {dx} {dy + 28} {dx + 62} {dy - 40}" fill="none" stroke="#9aa3c7" stroke-width="2"/>
      <path d="M {dx - 40} {dy - 40} Q {dx} {dy + 4} {dx + 40} {dy - 40}" fill="none" stroke="#b9c0dc" stroke-width="1"/>
      <path d="M {dx - 50} {dy - 40} L {dx} {dy - 92} L {dx + 50} {dy - 40}" fill="none" stroke="#9aa3c7" stroke-width="1.5"/>
      <circle cx="{dx}" cy="{dy - 94}" r="5" fill="#ff4d4d" class="blink"/>
      <g fill="none" stroke="#8fd8ff" stroke-width="2">
        <path class="pulse" d="M {dx - 18} {dy - 110} Q {dx} {dy - 124} {dx + 18} {dy - 110}"/>
        <path class="pulse" style="animation-delay:.7s" d="M {dx - 18} {dy - 110} Q {dx} {dy - 124} {dx + 18} {dy - 110}"/>
        <path class="pulse" style="animation-delay:1.4s" d="M {dx - 18} {dy - 110} Q {dx} {dy - 124} {dx + 18} {dy - 110}"/>
      </g>
    </g>
  </g>
</g>"""
    css = """
.wave{animation:wave 3.5s linear infinite}
@keyframes wave{from{transform:translateX(0)}to{transform:translateX(-250px)}}
.bar{animation-name:bar;animation-iteration-count:infinite;animation-direction:alternate;animation-timing-function:ease-in-out;transform-box:fill-box;transform-origin:50% 100%}
@keyframes bar{from{transform:scaleY(.15)}to{transform:scaleY(1)}}
.pulse{animation:pulse 2.1s ease-out infinite;transform-box:fill-box;transform-origin:50% 100%;opacity:0}
@keyframes pulse{0%{transform:translateY(0) scale(.6);opacity:0}15%{opacity:1}100%{transform:translateY(-60px) scale(2.2);opacity:0}}
"""
    defs = "".join(clips) + """
<clipPath id="scope"><rect x="40" y="62" width="920" height="88" rx="6"/></clipPath>
<pattern id="grid" width="23" height="22" patternUnits="userSpaceOnUse" x="40" y="62">
  <path d="M 23 0 L 0 0 0 22" fill="none" stroke="#8fd8ff" stroke-opacity=".08"/>
</pattern>
<linearGradient id="fade" x1="0" x2="1">
  <stop offset="0" stop-color="#070a16"/><stop offset=".06" stop-color="#070a16" stop-opacity="0"/>
  <stop offset=".94" stop-color="#070a16" stop-opacity="0"/><stop offset="1" stop-color="#070a16"/>
</linearGradient>
"""
    body = f"""
{stars(rng, W, H, 90, bright=.7)}
<g font-family="{MONO}" font-size="11.5" letter-spacing="1.5">
  <circle cx="40" cy="36" r="3.5" fill="#ff4d4d" class="blink"/>
  <text x="52" y="40" fill="#ffffff" opacity=".85">DECODING TRANSMISSION</text>
  <text x="960" y="40" text-anchor="end" fill="#8fd8ff" opacity=".75">X-BAND  /  8.4 GHz  /  SNR 21.4 dB</text>
</g>
<rect x="40" y="62" width="920" height="88" rx="6" fill="#070a16" stroke="#8fd8ff" stroke-opacity=".25"/>
<rect x="40" y="62" width="920" height="88" fill="url(#grid)"/>
<g clip-path="url(#scope)">
  <path class="wave" d="{wave}" fill="none" stroke="#8fd8ff" stroke-width="1.6" filter="url(#glow)"/>
  <rect x="40" y="62" width="920" height="88" fill="url(#fade)"/>
</g>
{dish}
<g font-family="{MONO}" font-size="15">
{chr(10).join(lines)}
</g>
{''.join(bars)}
<line x1="796" y1="342" x2="962" y2="342" stroke="#8fd8ff" stroke-opacity=".4"/>
<text x="796" y="362" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="#8fd8ff" opacity=".7">SPECTRUM</text>
"""
    title = " ".join(m[0] for m in MESSAGE)
    (OUT / "transmission.svg").write_text(svg(W, H, defs, css, body, title), encoding="utf-8")


# ============================== CARTA ESTELAR ===============================
def skychart():
    rng = random.Random(21)
    W, H = 1000, 720
    # rejilla celeste estilo atlas antiguo
    gx, gy = 500, 1780
    radii = list(range(1100, 1780, 90))
    grid = []
    for r in radii:
        grid.append(f'<circle cx="{gx}" cy="{gy}" r="{r}" fill="none" stroke="#7f8bb8" stroke-opacity=".14" stroke-dasharray="2 5"/>')
    for a in range(-30, 31, 10):
        ang = math.radians(a - 90)
        grid.append(f'<line x1="{gx}" y1="{gy}" x2="{gx + 1700 * math.cos(ang):.0f}" y2="{gy + 1700 * math.sin(ang):.0f}" '
                    f'stroke="#7f8bb8" stroke-opacity=".12" stroke-dasharray="2 5"/>')
    for k, r in enumerate(radii):
        if r > gx - 14:
            yy = gy - math.sqrt(r * r - (gx - 14) ** 2)
            if 20 < yy < H - 10:
                grid.append(f'<text x="14" y="{yy - 4:.0f}" font-family="{MONO}" font-size="9" fill="#7f8bb8" opacity=".55">+{k * 10}°</text>')

    # Vía Láctea
    ang = -26

    def mw(r):
        u = r.uniform(-650, 650)
        v = r.gauss(0, 45)
        a = math.radians(ang)
        return 500 + u * math.cos(a) - v * math.sin(a), 360 + u * math.sin(a) + v * math.cos(a)
    milky = f"""
<g transform="translate(0 80)"><g transform="rotate({ang} 500 280)" filter="url(#blur)">
  <ellipse cx="500" cy="280" rx="640" ry="70" fill="#2c2f5e" opacity=".55"/>
  <ellipse cx="460" cy="285" rx="420" ry="30" fill="#5b5490" opacity=".35"/>
  <ellipse cx="560" cy="270" rx="200" ry="14" fill="#0a0a18" opacity=".7"/>
</g></g>
{stars(rng, W, H, 420, bright=.6, area=mw)}"""

    css, cons = [], []
    cycle = 18.0
    seg_i = 0
    for cname, sub, (nx, ny), st, edges in CONSTELLATIONS:
        g = []
        for a, b in edges:
            x1, y1 = st[a][:2]
            x2, y2 = st[b][:2]
            ln = math.hypot(x2 - x1, y2 - y1)
            s = 1 + seg_i * 0.6  # inicio del trazo en segundos
            p0, p1 = s / cycle * 100, (s + 0.8) / cycle * 100
            css.append(f".k{seg_i}{{stroke-dasharray:{ln:.1f};animation:k{seg_i} {cycle}s ease-in-out infinite}}"
                       f"@keyframes k{seg_i}{{0%,{p0:.1f}%{{stroke-dashoffset:{ln:.1f};opacity:1}}"
                       f"{p1:.1f}%,92%{{stroke-dashoffset:0;opacity:1}}98%,100%{{stroke-dashoffset:0;opacity:0}}}}")
            g.append(f'<line class="k{seg_i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#f0c987" stroke-opacity=".6" stroke-width="1.2"/>')
            seg_i += 1
        for sid, (x, y, b, label, side) in st.items():
            g.append(f'<circle cx="{x}" cy="{y}" r="{b * 3.2:.1f}" fill="#bcd4ff" opacity=".18" filter="url(#glow)"/>'
                     f'<circle cx="{x}" cy="{y}" r="{b:.1f}" fill="#ffffff" class="tw{rng.randint(1, 3)}" style="animation-delay:-{rng.uniform(0, 4):.1f}s"/>')
            if side == "r":
                g.append(f'<text x="{x + b + 9:.0f}" y="{y + 4}" font-family="{SANS}" font-size="13" fill="#e8ecff">{esc(label)}</text>')
            else:
                g.append(f'<text x="{x - b - 9:.0f}" y="{y + 4}" text-anchor="end" font-family="{SANS}" font-size="13" fill="#e8ecff">{esc(label)}</text>')
        g.append(f'<text x="{nx}" y="{ny}" font-family="{SERIF}" font-style="italic" font-size="22" fill="#f0c987" letter-spacing="1">{esc(cname)}</text>'
                 f'<text x="{nx + 2}" y="{ny + 18}" font-family="{MONO}" font-size="10.5" letter-spacing="1.5" fill="#8f99c4">{esc(sub.upper())}</text>')
        cons.append("\n".join(g))

    s1c, s1 = shooting("sc", 300, 20, 680, 140, 13, 3)
    body = f"""
{''.join(grid)}
{milky}
{stars(rng, W, H, 160, bright=.9)}
{s1}
<g font-family="{MONO}" letter-spacing="2">
  <text x="40" y="44" font-size="12.5" fill="#ffffff" opacity=".9">SKY CHART</text>
  <text x="40" y="62" font-size="10.5" fill="#8f99c4" letter-spacing="1">WHAT I WORK WITH, AND WHAT I WONDER ABOUT</text>
  <text x="960" y="702" text-anchor="end" font-size="10" fill="#8f99c4" opacity=".8" letter-spacing="1.5">EPOCH J2026.9  /  NOT TO SCALE</text>
</g>
{chr(10).join(cons)}
"""
    labels = [s[3] for c in CONSTELLATIONS for s in c[3].values()]
    (OUT / "skychart.svg").write_text(svg(W, H, "", "".join(css) + s1c, body, "Sky chart: " + ", ".join(labels)), encoding="utf-8")


# ============================== FOOTER ======================================
def footer():
    rng = random.Random(5)
    W, H = 1000, 260
    path = "M 160 236 C 320 200 540 120 1100 -60"
    defs = """
<radialGradient id="earth" cx="50%" cy="0%" r="60%">
  <stop offset="0" stop-color="#0d1a3a"/><stop offset="1" stop-color="#02040b"/>
</radialGradient>
<linearGradient id="flame" x1="1" x2="0">
  <stop offset="0" stop-color="#fff6c8"/><stop offset=".45" stop-color="#ffab4a"/><stop offset="1" stop-color="#ff4a6e" stop-opacity="0"/>
</linearGradient>
"""
    css = """
.flame{animation:flame .14s ease-in-out infinite alternate;transform-box:fill-box;transform-origin:100% 50%}
@keyframes flame{from{transform:scaleX(.75)}to{transform:scaleX(1.2)}}
.atmo{animation:atmo 7s ease-in-out infinite alternate}
@keyframes atmo{from{opacity:.55}to{opacity:1}}
"""
    body = f"""
{stars(rng, W, H, 140)}
<circle cx="{W / 2}" cy="1215" r="990" fill="#4fb6ff" opacity=".45" filter="url(#soft)" class="atmo"/>
<circle cx="{W / 2}" cy="1215" r="990" fill="none" stroke="#9fdcff" stroke-width="1.5" opacity=".9"/>
<circle cx="{W / 2}" cy="1215" r="989" fill="url(#earth)"/>
<path d="{path}" fill="none" stroke="#ffffff" stroke-opacity=".18" stroke-dasharray="2 7"/>
<g>
  <animateMotion dur="9s" repeatCount="indefinite" rotate="auto" path="{path}"
    keyPoints="0;0;1;1" keyTimes="0;.15;.75;1" calcMode="spline" keySplines="0 0 1 1;.5 0 .9 .6;0 0 1 1"/>
  <path class="flame" d="M -14 -4 L -46 0 L -14 4 Z" fill="url(#flame)"/>
  <path d="M -14 -7 L 10 -7 Q 22 -6 27 0 Q 22 6 10 7 L -14 7 Z" fill="#f4f6ff"/>
  <path d="M 10 -7 Q 22 -6 27 0 Q 22 6 10 7 Z" fill="#ff5a5a"/>
  <path d="M -14 -7 L -21 -14 L -6 -7 Z M -14 7 L -21 14 L -6 7 Z" fill="#8fd8ff"/>
  <circle cx="2" cy="0" r="2.8" fill="#0d1a3a" stroke="#8fd8ff" stroke-width="1"/>
</g>
<text x="{W / 2}" y="98" text-anchor="middle" font-family="{SERIF}" font-size="23" font-style="italic" fill="#ffffff">{esc(QUOTE)}</text>
<text x="{W / 2}" y="130" text-anchor="middle" font-family="{MONO}" font-size="11.5" letter-spacing="3" fill="#f0c987">{esc(AUTHOR)}</text>
<text x="{W / 2}" y="200" text-anchor="middle" font-family="{MONO}" font-size="10.5" letter-spacing="2" fill="#8fd8ff" opacity=".8">END OF TRANSMISSION  /  THANKS FOR STOPPING BY</text>
"""
    (OUT / "footer.svg").write_text(svg(W, H, defs, css, body, f"{QUOTE} — {AUTHOR.title()}"), encoding="utf-8")


# ============================== BOTONES =====================================
def link_buttons():
    for old in OUT.glob("link-*.svg"):
        old.unlink()
    buttons = [(label, f"link-{label.lower()}", "out") for label, _url in LINKS]
    buttons.append(("BACK TO TOP", "back-to-top", "up"))
    for label, fname, arrow in buttons:
        w = 64 + len(label) * 9 + 40
        h = 42
        if arrow == "up":
            icon = (f'<g class="u"><path d="M {w - 24} {h / 2 + 7} L {w - 24} {h / 2 - 7} M {w - 30} {h / 2 - 1} '
                    f'L {w - 24} {h / 2 - 7} L {w - 18} {h / 2 - 1}"/></g>')
        else:
            icon = (f'<path d="M {w - 30} {h / 2 + 6} L {w - 18} {h / 2 - 6} M {w - 27} {h / 2 - 6} '
                    f'L {w - 18} {h / 2 - 6} L {w - 18} {h / 2 + 3}"/>')
        body = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>{esc(label.title())}</title>
<style>.d{{animation:d 2s ease-in-out infinite}}@keyframes d{{50%{{opacity:.25}}}}
.u{{animation:u 1.6s ease-in-out infinite}}@keyframes u{{50%{{transform:translateY(-3px)}}}}</style>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="8" fill="#05050d" stroke="#8fd8ff" stroke-opacity=".55" stroke-width="1.5"/>
<circle cx="20" cy="{h / 2}" r="3.5" fill="#8fd8ff" class="d"/>
<text x="34" y="{h / 2 + 5}" font-family="{MONO}" font-size="14" letter-spacing="2" fill="#ffffff">{esc(label)}</text>
<g fill="none" stroke="#f0c987" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{icon}</g>
</svg>"""
        (OUT / f"{fname}.svg").write_text(body, encoding="utf-8")


if __name__ == "__main__":
    for old in ("console.svg", "orbit.svg"):
        (OUT / old).unlink(missing_ok=True)
    header(); transmission(); skychart(); footer(); link_buttons()
    print("SVGs generados en", OUT)
