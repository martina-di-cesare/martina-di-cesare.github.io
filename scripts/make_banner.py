"""Generate images/banner.svg: a neutron star sitting in a curved-spacetime grid.

Run from anywhere:  python scripts/make_banner.py
Only the standard library is needed. Change SEED for a different star field.
"""
import math
import random
from pathlib import Path

# ---- palette (keep in sync with css/style.css) ----
BANNER = "#2B2E52"
BANNER_DOTS = "#484C7A"
BANNER_GRID = "#9EA2CC"
GOLD = "#E8C27A"

W, H = 1400, 252
SEED = 7
OUT = Path(__file__).resolve().parent.parent / "images" / "banner.svg"

# Centre of the gravity well (in surface coordinates)
WELL_X, WELL_Y = 8.6, 3.5


def project(x, y, z):
    """Perspective projection of a surface point to SVG coordinates."""
    d = y + 2.0
    return 700 + 230 * x / d, 10 + 230 * (2.2 - z) / d


def height(x, y):
    """Deep gravity well plus ripples spreading outwards."""
    r = math.hypot(x - WELL_X, y - WELL_Y)
    well = -2.4 / math.sqrt(1 + (r / 0.55) ** 2) * math.exp(-((r / 4.5) ** 2))
    ripple = 0.2 * (1 - math.exp(-((r / 1.4) ** 2))) / math.sqrt(r + 1) * math.sin(3.6 * r)
    return well + ripple


def frange(a, b, step):
    n = int(round((b - a) / step))
    return [a + i * step for i in range(n + 1)]


def visible(px, py, margin=40):
    return -margin <= px <= W + margin and -margin <= py <= H + margin


def polylines(points):
    """Split a sampled curve into runs that lie (roughly) inside the canvas."""
    runs, cur = [], []
    for p in points:
        if visible(*p):
            cur.append(p)
        else:
            if len(cur) > 1:
                runs.append(cur)
            cur = []
    if len(cur) > 1:
        runs.append(cur)
    return runs


def decimate(run, min_px=4.0):
    """Drop points closer than min_px to the last kept one (keeps the file small)."""
    kept = [run[0]]
    for p in run[1:-1]:
        if math.hypot(p[0] - kept[-1][0], p[1] - kept[-1][1]) >= min_px:
            kept.append(p)
    kept.append(run[-1])
    return kept


def path_d(run):
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in run)


def grid_paths():
    ds = []
    # lines of constant y (every 0.4), x from -34 to 34
    for y in frange(0, 14, 0.4):
        pts = [project(x, y, height(x, y)) for x in frange(-34, 34, 0.05)]
        ds += [path_d(decimate(r)) for r in polylines(pts)]
    # lines of constant x (every 0.5), y from 0 to 14
    for x in frange(-34, 34, 0.5):
        pts = [project(x, y, height(x, y)) for y in frange(0, 14, 0.05)]
        ds += [path_d(decimate(r)) for r in polylines(pts)]
    return ds


def star_field(rng, n=150):
    return [(rng.uniform(0, W), rng.uniform(2, 40)) for _ in range(n)]


def beam(cx, cy, angle_deg, length=340, half_width_deg=6):
    """Cone polygon + centre line; angle measured clockwise from 'up'."""
    def tip(a):
        t = math.radians(a)
        return cx + length * math.sin(t), cy - length * math.cos(t)

    l, r = tip(angle_deg - half_width_deg), tip(angle_deg + half_width_deg)
    c = tip(angle_deg)
    cone = f"M{cx:.1f},{cy:.1f} L{l[0]:.1f},{l[1]:.1f} L{r[0]:.1f},{r[1]:.1f} Z"
    line = f"M{cx:.1f},{cy:.1f} L{c[0]:.1f},{c[1]:.1f}"
    return cone, line


def spin_arrow(cx, cy, rx=28, ry=8, start=200, end=-40, steps=80):
    """Elliptical arc (y down, so 90deg is the front/bottom) plus arrowhead."""
    pts = []
    for i in range(steps + 1):
        t = math.radians(start + (end - start) * i / steps)
        pts.append((cx + rx * math.cos(t), cy + ry * math.sin(t)))
    # direction of travel at the end (angle decreasing)
    t = math.radians(end)
    dx, dy = rx * math.sin(t), -ry * math.cos(t)
    n = math.hypot(dx, dy)
    ux, uy = dx / n, dy / n
    ex, ey = pts[-1]
    length, half = 8, 4.5
    tipx, tipy = ex + ux * length * 0.6, ey + uy * length * 0.6
    bx, by = tipx - ux * length, tipy - uy * length
    head = (
        f"M{tipx:.1f},{tipy:.1f} "
        f"L{bx - uy * half:.1f},{by + ux * half:.1f} "
        f"L{bx + uy * half:.1f},{by - ux * half:.1f} Z"
    )
    return path_d(pts), head


def build():
    rng = random.Random(SEED)
    sx, sy = project(WELL_X, WELL_Y, -1.32)
    sx, sy = round(sx, 1), round(sy, 1)

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" '
        f'preserveAspectRatio="xMidYMid slice" role="img" '
        f'aria-label="A neutron star with light beams sitting in a curved spacetime grid">',
        "<defs>",
        '<linearGradient id="fade" x1="0" y1="20" x2="0" y2="210" gradientUnits="userSpaceOnUse">'
        '<stop offset="0" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset="1" stop-color="#fff" stop-opacity="1"/></linearGradient>',
        f'<mask id="horizon" maskUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">'
        f'<rect width="{W}" height="{H}" fill="url(#fade)"/></mask>',
        "</defs>",
        f'<rect width="{W}" height="{H}" fill="{BANNER}"/>',
    ]

    # 1. stars
    dots = " ".join(f"M{x:.1f},{y:.1f}h0" for x, y in star_field(rng))
    out.append(
        f'<path d="{dots}" stroke="{BANNER_DOTS}" stroke-width="2" stroke-linecap="round" fill="none"/>'
    )

    # 2. spacetime grid
    out.append(
        f'<g mask="url(#horizon)"><g fill="none" stroke="{BANNER_GRID}" stroke-width="0.9" '
        f'opacity="0.5" stroke-linejoin="round">'
    )
    out += [f'<path d="{d}"/>' for d in grid_paths()]
    out.append("</g></g>")

    # 3. neutron star + halo
    out.append(f'<circle cx="{sx}" cy="{sy}" r="36" fill="{GOLD}" opacity="0.14"/>')
    out.append(f'<circle cx="{sx}" cy="{sy}" r="17" fill="{GOLD}"/>')

    # 4. beams along the magnetic axis (24deg from vertical)
    for ang in (24, 24 + 180):
        cone, line = beam(sx, sy, ang)
        out.append(f'<path d="{cone}" fill="{GOLD}" opacity="0.28"/>')
        out.append(f'<path d="{line}" stroke="{GOLD}" stroke-width="1.2" opacity="0.75"/>')

    # 5. spin axis
    out.append(
        f'<line x1="{sx}" y1="{sy - 105:.1f}" x2="{sx}" y2="{sy + 60:.1f}" '
        f'stroke="{BANNER_GRID}" stroke-width="1.2" stroke-dasharray="4 5"/>'
    )

    # 6. spin arrow
    arc, head = spin_arrow(sx, sy - 62)
    out.append(f'<path d="{arc}" fill="none" stroke="{BANNER_GRID}" stroke-width="1.6" stroke-linecap="round"/>')
    out.append(f'<path d="{head}" fill="{BANNER_GRID}"/>')

    out.append("</svg>")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(build(), encoding="utf-8")
    print(f"wrote {OUT} ({OUT.stat().st_size / 1024:.0f} KB)")
