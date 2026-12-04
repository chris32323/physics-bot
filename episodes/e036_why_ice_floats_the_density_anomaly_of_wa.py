from engine.style import *

TOPIC = "Why Ice Floats"
TITLE = "Why does ice float when most solids sink? #physics #shorts"
DESCRIPTION = (
    "Water forms an unusually open crystal structure when it freezes. "
    "See how hydrogen bonds explain ice floating and water's density maximum."
)
TAGS = ["physics", "water", "ice", "density", "hydrogen bonds", "science"]

# Densities in kg/m³, approximately at atmospheric pressure.
# The liquid/ice comparison uses values near the melting point.
RHO_WATER = 999.84
RHO_ICE = 916.7
PEAK_TEMP = 3.98

SUBMERGED = RHO_ICE / RHO_WATER
LESS_DENSE = 100 * (1 - SUBMERGED)
VOLUME_RATIO = RHO_WATER / RHO_ICE

FACTS = {
    "peak": f"{PEAK_TEMP:.0f}",
    "less": f"{LESS_DENSE:.0f}",
    "under": f"{100 * SUBMERGED:.0f}",
    "expansion": f"{100 * (VOLUME_RATIO - 1):.0f}",
}

# A two-dimensional visual shorthand, not a literal crystal cross section.
LIQUID_POINTS = [
    (250, 1210), (370, 1255), (475, 1185),
    (590, 1260), (710, 1200), (810, 1270),
    (295, 1080), (425, 1060), (555, 1105),
    (690, 1060), (805, 1100), (355, 930),
]

ICE_POINTS = []
for k in range(6):
    angle = math.radians(30 + 60 * k)
    ICE_POINTS.append((530 + 200 * math.cos(angle),
                       1120 + 200 * math.sin(angle)))
for k in range(6):
    angle = math.radians(30 + 60 * k)
    ICE_POINTS.append((530 + 290 * math.cos(angle),
                       1120 + 290 * math.sin(angle)))

ICE_EDGES = [(k, (k + 1) % 6) for k in range(6)]
ICE_EDGES += [(k, k + 6) for k in range(6)]


def molecule(c, x, y, alpha=1):
    c.ball(x, y, r=19, color=PINK, alpha=alpha)
    c.ball(x - 19, y + 17, r=9, color=FG, alpha=alpha)
    c.ball(x + 19, y + 17, r=9, color=FG, alpha=alpha)


def floating_cube(c, surface, size, x, alpha=1, bob=0):
    bottom = surface - size * SUBMERGED + bob
    c.panel(x, bottom + size / 2, size, size,
            edge=BLUE, fill=PANEL, radius=22, lw=5, alpha=alpha)
    c.line([x - size * 0.30, x + size * 0.12],
           [bottom + size * 0.75, bottom + size * 0.84],
           color=FG, lw=5, alpha=0.75 * alpha)
    c.line([x - size * 0.30, x - size * 0.30],
           [bottom + size * 0.75, bottom + size * 0.45],
           color=FG, lw=4, alpha=0.45 * alpha)
    return bottom


# ---------------------------------------------------------------- 1 · hook
def hook(c):
    c.heading(520, 1615, "Solid water.\nStill floating.", size=64)
    surface = 1250
    c.rect(100, 690, 850, surface - 690, BLUE, alpha=0.10)
    bob = 7 * math.sin(2 * (c.t - c.cue(0)))
    floating_cube(c, surface, 360, 520, bob=bob)
    c.line([100, 950], [surface, surface], color=BLUE, lw=5, glow=True)
    c.text(520, 790, "ICE", size=42, color=BLUE, weight="bold")
    a = c.appear(1, 0.2, 0.7)
    c.text(520, 650, "Freezing can open things up.", size=36,
           color=YELLOW, alpha=a)


# ---------------------------------------------------------------- 2 · molecular mechanism
def structure(c):
    p = c.appear(1, 0.15, 1.7)
    c.text(520, 1550, "LIQUID  →  ICE", size=42, color=BLUE)
    c.text(520, 1480, "Molecules and bonds: schematic", size=26, color=MUTED)

    points = []
    elapsed = max(0, c.t - c.cue(0))
    for k, ((lx, ly), (ix, iy)) in enumerate(zip(LIQUID_POINTS, ICE_POINTS)):
        jx = 9 * math.sin(2.3 * elapsed + 1.7 * k)
        jy = 9 * math.cos(1.9 * elapsed + 1.2 * k)
        points.append((lerp(lx + jx, ix, p), lerp(ly + jy, iy, p)))

    # Liquid connections crossfade between neighboring arrangements.
    for k in range(len(points) - 1):
        x0, y0 = points[k]
        x1, y1 = points[k + 1]
        flicker = 0.3 + 0.3 * math.sin(2.2 * elapsed + k)
        c.line([x0, x1], [y0, y1], color=GREEN, lw=3,
               alpha=(1 - p) * flicker, dash=(3, 4))

    for i, j in ICE_EDGES:
        x0, y0 = points[i]
        x1, y1 = points[j]
        c.line([x0, x1], [y0, y1], color=GREEN, lw=4,
               alpha=p * 0.85, dash=(4, 4))

    for x, y in points:
        molecule(c, x, y)

    c.text(530, 1120, "OPEN\nSPACE", size=34, color=YELLOW, alpha=p)
    c.text(520, 720, "Same mass", size=36, alpha=c.appear(2, 0.1))
    c.text(520, 640, "More volume  →  lower density", size=36,
           color=YELLOW, alpha=c.appear(2, 0.6))


# ---------------------------------------------------------------- 3 · the density anomaly
# Approximate liquid-water density fit for temperatures near 0–20 °C.
def liquid_density(temp):
    return 1000 * (
        1 - ((temp + 288.9414) /
             (508929.2 * (temp + 68.12963))) * (temp - 3.9863) ** 2
    )


def density_curve(c):
    x0, y0, width, height = 190, 920, 680, 470

    def gx(temp):
        return x0 + temp / 12 * width

    def gy(temp):
        return y0 + (liquid_density(temp) - 999.45) / 0.60 * height

    c.text(520, 1550, "Liquid water", size=42, color=BLUE)
    c.line([x0, x0 + width], [y0, y0], color=MUTED, lw=3)
    c.arrow(x0, y0, x0, y0 + height + 30, MUTED, lw=3, glow=False)
    c.text(110, 1180, "Denser", size=28, color=MUTED)
    c.text(520, 840, "Warmer  →", size=30, color=ORANGE)

    reveal = c.appear(0, 0.1, 1.8)
    temps = np.linspace(0, 12 * reveal, 90)
    c.line([gx(t) for t in temps], [gy(t) for t in temps],
           color=BLUE, lw=6, glow=True)

    peak_x, peak_y = gx(PEAK_TEMP), gy(PEAK_TEMP)
    a = c.appear(0, 1.6, 0.5)
    c.dot(peak_x, peak_y, 12, YELLOW, a)
    c.text(peak_x, peak_y + 65, FACTS["peak"] + "°C", size=42,
           color=YELLOW, alpha=a)

    # Travel left from the density maximum as the water cools.
    cool = c.appear(1, 0.2, 2.0)
    temp = PEAK_TEMP * (1 - cool)
    c.ring(gx(temp), gy(temp), 24, ORANGE, lw=4,
           alpha=c.appear(1, 0.1))
    c.text(520, 710, "Below the peak: cooling expands water", size=32,
           color=ORANGE, alpha=c.appear(1, 0.3))
    c.text(520, 625, "Ordinary atmospheric pressure", size=26, color=MUTED)


# ---------------------------------------------------------------- 4 · test with a floating cube
def comparison(c):
    surface, size, x = 1340, 430, 440
    c.text(520, 1560, "Near the freezing point", size=38)
    c.rect(110, 780, 810, surface - 780, BLUE, alpha=0.10)
    bottom = floating_cube(c, surface, size, x)
    c.line([110, 920], [surface, surface], color=BLUE, lw=5, glow=True)

    a = c.appear(0, 0.2)
    c.text(520, 720, FACTS["less"] + "% less dense", size=46,
           color=YELLOW, alpha=a)

    b = c.appear(1, 0.15, 0.7)
    bx = 760
    c.line([bx, bx], [bottom, surface], color=YELLOW, lw=4, alpha=b)
    for yy in (bottom, surface):
        c.line([bx - 18, bx + 18], [yy, yy], color=YELLOW, lw=4, alpha=b)
    c.text(855, (bottom + surface) / 2, FACTS["under"] + "%",
           size=42, color=YELLOW, alpha=b)
    c.text(520, 650, "submerged volume / total volume",
           size=36, color=MUTED, alpha=b)
    c.text(520, 590, r"$= \rho_{\mathrm{ice}} \,/\, \rho_{\mathrm{water}}$",
           size=42, color=MUTED, alpha=b)


# ---------------------------------------------------------------- 5 · takeaway
def outro(c):
    c.heading(520, 1590, "Ice floats because\nwater opens up.", size=60)
    c.text(520, 1430, "Same mass. More space.", size=38, color=YELLOW)

    # A persistent open ring echoes the crystal diagram.
    cx, cy, radius = 520, 1110, 210
    pts = []
    for k in range(6):
        angle = math.radians(30 + 60 * k)
        pts.append((cx + radius * math.cos(angle),
                    cy + radius * math.sin(angle)))
    for k in range(6):
        x0, y0 = pts[k]
        x1, y1 = pts[(k + 1) % 6]
        c.line([x0, x1], [y0, y1], color=GREEN, lw=5, dash=(4, 4))
    for x, y in pts:
        molecule(c, x, y)
    c.text(520, 1110, "Lower\ndensity", size=40, color=YELLOW)

    a = c.appear(1, 0.1)
    c.panel(520, 740, 650, 130, fill=PINK, radius=60, alpha=a)
    c.text(520, 740, "Follow for more physics", size=36,
           color=FG, weight="bold", alpha=a)


SCENES = [
    Scene(hook, header=None, steps=[
        Step("Why does solid water refuse to sink?",
             sfx=[("note", 0.1, {"n": 3})]),
        Step("Most substances pack tighter when freezing, but water builds a more open structure.",
             pause=0.4),
    ]),
    Scene(structure, header="An open crystal", steps=[
        Step("Liquid water molecules constantly move and rearrange their hydrogen bonds.",
             pause=0.3),
        Step("Freezing organizes those bonds into an open crystal lattice.",
             pause=0.8, sfx=[("whoosh", 0.2)]),
        Step("The same mass occupies more space, so density drops.",
             pause=0.5, sfx=[("note", 0.6, {"n": 5})]),
    ]),
    Scene(density_curve, header="The density peak", steps=[
        Step("At ordinary atmospheric pressure, water is densest near {peak} degrees Celsius.",
             sub="At ordinary atmospheric pressure, water is densest near {peak}°C.",
             pause=0.6),
        Step("Below that, increasingly open molecular arrangements outweigh ordinary thermal contraction.",
             pause=0.7),
    ]),
    Scene(comparison, header="How much stays below?", steps=[
        Step("Near freezing, ice is about {less} percent less dense than liquid water.",
             sub="Near freezing, ice is about {less}% less dense than liquid water.",
             pause=0.4),
        Step("So roughly {under} percent of a floating ice cube sits underwater.",
             sub="So roughly {under}% of a floating ice cube sits underwater.",
             pause=0.8, sfx=[("chime", 0.4, {"n": 5})]),
    ]),
    Scene(outro, header=None, steps=[
        Step("Ice floats because its hydrogen bonded structure spreads the same mass across more volume.",
             pause=0.4),
        Step("Follow for more physics like this.",
             pause=0.7, sfx=[("note", 0.1, {"n": 3})]),
    ]),
]
