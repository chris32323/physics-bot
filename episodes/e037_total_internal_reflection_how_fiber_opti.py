from engine.style import *

TOPIC = "Total Internal Reflection"
TITLE = "How glass traps light inside a fiber #physics #shorts"
DESCRIPTION = (
    "Fiber optics guide light using total internal reflection, not mirrored walls. "
    "See the critical angle and why lower-index cladding matters."
)
TAGS = ["physics", "fiber optics", "light", "total internal reflection", "science"]

# All numerical physics labels are generated here.
N_GLASS = 1.50
N_AIR = 1.00
CRITICAL = math.degrees(math.asin(N_AIR / N_GLASS))
LOW_ANGLE = 30.0
HIGH_ANGLE = 55.0

FACTS = {
    "critical": f"{CRITICAL:.0f}",
    "critical_precise": f"{CRITICAL:.1f}",
    "glass": f"{N_GLASS:.2f}",
    "air": f"{N_AIR:.2f}",
    "low_angle": f"{LOW_ANGLE:.0f}",
    "high_angle": f"{HIGH_ANGLE:.0f}",
}

FIBER_POINTS = [
    (120, 1100),
    (330, 1130),
    (750, 1070),
    (940, 1097.142857),
]
FIBER_LENGTHS = [
    math.hypot(b[0] - a[0], b[1] - a[1])
    for a, b in zip(FIBER_POINTS[:-1], FIBER_POINTS[1:])
]
FIBER_TOTAL = sum(FIBER_LENGTHS)


def fiber_shell(c, alpha=1.0):
    c.panel(530, 1100, 860, 270, edge=PURPLE, alpha=alpha, radius=32)
    c.rect(100, 1070, 860, 60, BLUE, 0.20 * alpha)
    c.line([100, 960], [1130, 1130], BLUE, lw=4, alpha=alpha)
    c.line([100, 960], [1070, 1070], BLUE, lw=4, alpha=alpha)
    c.line(
        [p[0] for p in FIBER_POINTS],
        [p[1] for p in FIBER_POINTS],
        PINK, lw=5, alpha=0.34 * alpha, glow=True,
    )


def fiber_pulse(c, progress, alpha=1.0):
    distance = clamp(progress) * FIBER_TOTAL
    remaining = distance
    xs = [FIBER_POINTS[0][0]]
    ys = [FIBER_POINTS[0][1]]
    x, y = FIBER_POINTS[0]
    for a, b, length in zip(
        FIBER_POINTS[:-1], FIBER_POINTS[1:], FIBER_LENGTHS
    ):
        f = min(max(remaining / length, 0.0), 1.0)
        x = lerp(a[0], b[0], f)
        y = lerp(a[1], b[1], f)
        xs.append(x)
        ys.append(y)
        remaining -= length
        if f < 1.0:
            break
    c.line(xs, ys, PINK, lw=6, alpha=alpha, glow=True)
    c.ball(x, y, r=15, color=PINK, alpha=alpha)
    c.ring(x, y, 29, PINK, lw=3, alpha=0.35 * alpha)


def interface(c, theta, normal_alpha=1.0, response_alpha=1.0):
    """Geometrically correct rays; theta is measured from the normal."""
    bx, by = 540, 1160
    length = 400
    angle = math.radians(theta)

    c.rect(90, 700, 900, 460, BLUE, 0.10)
    c.line([90, 990], [by, by], BLUE, lw=5)
    c.text(130, 1430, "LOWER INDEX", size=29, color=PURPLE, ha="left")
    c.text(130, 750, "HIGHER INDEX", size=29, color=BLUE, ha="left")

    c.line(
        [bx, bx], [850, 1480], MUTED, lw=2,
        alpha=normal_alpha, dash=(5, 5),
    )
    c.text(
        570, 1410, "normal", size=28, color=MUTED,
        ha="left", alpha=normal_alpha,
    )

    sx = bx - length * math.sin(angle)
    sy = by - length * math.cos(angle)
    c.arrow(sx, sy, bx, by, PINK, lw=7)

    c.arc(
        bx, by, 100, 270 - theta, 270, YELLOW,
        lw=3, alpha=normal_alpha,
    )
    c.text(
        505, 1010, r"$\theta$", size=37,
        color=YELLOW, alpha=normal_alpha,
    )

    snell = N_GLASS * math.sin(angle) / N_AIR
    tir = snell > 1.0

    # A partial reflection exists below the critical angle, too.
    reflection_alpha = response_alpha * (1.0 if tir else 0.25)
    c.arrow(
        bx, by,
        bx + length * math.sin(angle),
        by - length * math.cos(angle),
        PINK, lw=7, alpha=reflection_alpha,
    )

    if not tir:
        transmitted = math.asin(min(snell, 1.0))
        c.arrow(
            bx, by,
            bx + 390 * math.sin(transmitted),
            by + 390 * math.cos(transmitted),
            ORANGE, lw=6, alpha=response_alpha,
        )
    c.ball(bx, by, r=12, color=PINK)


# ---------------------------------------------------------------- 1: hook
def hook(c):
    c.heading(530, 1570, "How does glass\ntrap light?", size=64)
    fiber_shell(c)
    # The entire guide and ray are visible in the thumbnail.
    c.text(530, 900, "NO MIRRORED WALLS", size=34, color=YELLOW)
    p = c.lin(c.cue(0) + 0.15, c.cue(0) + 2.65)
    fiber_pulse(c, p)
    a = c.appear(1, 0.15)
    c.text(530, 720, "Light carries the signal", size=34, color=FG, alpha=a)


# ---------------------------------------------------------------- 2: boundary and angle convention
def boundary(c):
    turn = c.ramp(c.cue(2) + 0.25, c.cue(2) + 2.0)
    theta = lerp(LOW_ANGLE, HIGH_ANGLE, turn)
    interface(
        c, theta,
        normal_alpha=c.appear(1, 0.15),
        response_alpha=c.appear(0, 0.4),
    )
    a = c.appear(2, 2.0)
    c.text(
        530, 630, "TOTAL INTERNAL REFLECTION",
        size=33, color=YELLOW, alpha=a,
    )


# ---------------------------------------------------------------- 3: numerical test
def test(c):
    p = c.ramp(c.cue(1) + 0.25, c.cue(1) + 3.0)
    theta = lerp(LOW_ANGLE, HIGH_ANGLE, p)
    interface(c, theta)

    c.text(
        530, 1590,
        "Glass " + FACTS["glass"] + "  →  Air " + FACTS["air"],
        size=35,
    )
    c.text(
        530, 1515,
        r"$\theta_c=\sin^{-1}(n_{\rm air}/n_{\rm glass})$",
        size=38, color=YELLOW,
    )

    c.panel(530, 655, 770, 100, edge=YELLOW)
    c.text(
        530, 655,
        "Critical angle ≈ " + FACTS["critical_precise"] + "°",
        size=38, color=YELLOW,
    )

    a = c.appear(1, 0.1)
    label = (
        "Some light crosses the boundary"
        if theta <= CRITICAL
        else "No propagating transmitted ray"
    )
    c.text(530, 825, label, size=29, color=FG, alpha=a)


# ---------------------------------------------------------------- 4: applying the idea to fiber
def fiber(c):
    fiber_shell(c)
    a = c.appear(0, 0.1)
    c.text(
        530, 1375, "CLADDING · lower index",
        size=35, color=PURPLE, alpha=a,
    )
    c.line([530, 530], [1325, 1245], PURPLE, lw=3, alpha=a)
    c.text(
        530, 870, "GLASS CORE · higher index",
        size=35, color=BLUE, alpha=a,
    )
    c.line([530, 530], [920, 1090], BLUE, lw=3, alpha=a)

    # Constant speed along the piecewise-linear physical ray.
    launch = c.cue(1) + 0.2
    progress = c.lin(launch, launch + 3.2)
    fiber_pulse(c, progress)

    b = c.appear(1, 0.1)
    c.text(
        530, 1535, "Suitable angles keep light guided",
        size=34, color=YELLOW, alpha=b,
    )

    loss = c.appear(2, 0.15)
    c.text(
        530, 675, "Absorption · scattering · tight bends",
        size=29, color=MUTED, alpha=loss,
    )


# ---------------------------------------------------------------- 5: takeaway
def outro(c):
    c.heading(530, 1560, "The boundary\nis the trick.", size=64)
    fiber_shell(c)
    fiber_pulse(c, c.lin(c.cue(0) + 0.15, c.cue(0) + 2.8))
    c.text(
        530, 890, "Higher-index core, lower-index cladding",
        size=32, color=YELLOW,
    )
    a = c.appear(1, 0.0)
    c.panel(530, 700, 610, 115, fill=PINK, alpha=a, radius=50)
    c.text(
        530, 700, "Follow for more", size=39,
        color=FG, weight="bold", alpha=a,
    )


SCENES = [
    Scene(hook, header=None, steps=[
        Step(
            "How can glass trap moving light?",
            pause=0.3, sfx=[("whoosh", 0.15)],
        ),
        Step(
            "Fiber optics guide light signals without needing mirrors along the cable.",
            pause=0.2,
        ),
    ]),
    Scene(boundary, header="At the boundary", steps=[
        Step(
            "Light can totally reflect when traveling toward a material with lower refractive index.",
            pause=0.2,
        ),
        Step(
            "The angle is measured from the normal, perpendicular to the boundary.",
            pause=0.4, sfx=[("pop", 0.2)],
        ),
        Step(
            "Beyond a critical angle, the light reflects entirely back inside.",
            pause=0.7, sfx=[("note", 2.0, {"n": 4})],
        ),
    ]),
    Scene(test, header="Test the angle", steps=[
        Step(
            "For glass into air, that critical angle is about {critical} degrees.",
            sub="For glass into air, the critical angle is about {critical}°.",
            pause=0.3, sfx=[("note", 0.2, {"n": 2})],
        ),
        Step(
            "Watch a shallower approach to the boundary turn transmission into total reflection.",
            pause=0.8,
        ),
    ]),
    Scene(fiber, header="Inside the cable", steps=[
        Step(
            "A fiber surrounds its glass core with cladding of slightly lower refractive index.",
            pause=0.2, sfx=[("pop", 0.15)],
        ),
        Step(
            "Light entering at suitable angles keeps reflecting between the core boundaries as it travels along the fiber.",
            pause=0.6, sfx=[("whoosh", 0.2)],
        ),
        Step(
            "Real fibers still lose light through absorption, scattering, and overly tight bends.",
            pause=0.2,
        ),
    ]),
    Scene(outro, header=None, steps=[
        Step(
            "The trick is the boundary, not a mirrored coating.",
            pause=0.4,
        ),
        Step(
            "Follow for more.",
            pause=0.7, sfx=[("chime", 0.1, {"n": 4})],
        ),
    ]),
]
