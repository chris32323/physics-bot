from engine.style import *

TOPIC = "Energy on a Roller Coaster"
TITLE = "Can a roller coaster climb back up? #physics #shorts"
DESCRIPTION = (
    "Watch gravitational potential energy become kinetic energy on a roller coaster. "
    "An ideal coaster regains its starting height; real rides lose mechanical energy to heat and sound."
)
TAGS = ["physics", "energy conservation", "roller coaster", "kinetic energy", "potential energy"]

# ---------------------------------------------------------------- physics
G = 9.81
HEIGHT = 20.0
MASS = 400.0
SPAN = 44.0
BOTTOM_SPEED = math.sqrt(2 * G * HEIGHT)
TOTAL_ENERGY = MASS * G * HEIGHT

# Spoken whole numbers are generated from the same rounded values as the labels.
NUMBER_WORDS = {
    20: "twenty",
}
FACTS = {
    "height": f"{HEIGHT:.0f}",
    "speed": f"{BOTTOM_SPEED:.0f}",
    "g": f"{G:.1f}",
    "height_words": NUMBER_WORDS[round(HEIGHT)],
    "speed_words": NUMBER_WORDS[round(BOTTOM_SPEED)],
}

# Track: h(u) = H(2u - 1)^2.
# Integrate dt = ds/v at interval midpoints. This handles release from rest
# on a nonhorizontal slope without introducing an artificial launch speed.
U_EDGES = np.linspace(0.0, 1.0, 1201)
U_MID = (U_EDGES[:-1] + U_EDGES[1:]) / 2
DH_DU = 4 * HEIGHT * (2 * U_MID - 1)
DS_DU = np.sqrt(SPAN ** 2 + DH_DU ** 2)
HEIGHT_MID = HEIGHT * (2 * U_MID - 1) ** 2
SPEED_MID = np.sqrt(2 * G * (HEIGHT - HEIGHT_MID))
DT = DS_DU / SPEED_MID * (U_EDGES[1] - U_EDGES[0])
TIME_EDGES = np.concatenate(([0.0], np.cumsum(DT)))
TRAVEL_TIME = float(TIME_EDGES[-1])
HALF_TIME = TRAVEL_TIME / 2

TRACK_U = np.linspace(0, 1, 100)


def height_fraction(u):
    return (2 * u - 1) ** 2


def position(u, base=760):
    return 140 + 760 * u, base + 360 * height_fraction(u)


def physical_u(seconds):
    return float(np.interp(
        max(0.0, min(seconds, TRAVEL_TIME)),
        TIME_EDGES,
        U_EDGES,
    ))


def track(c, base=760, alpha=1):
    xs = 140 + 760 * TRACK_U
    ys = base + 360 * (2 * TRACK_U - 1) ** 2
    c.line(xs, ys, MUTED, lw=8, alpha=alpha)
    c.line(xs, ys + 12, FG, lw=2, alpha=0.45 * alpha)
    for u in (0.0, 0.18, 0.5, 0.82, 1.0):
        x, y = position(u, base)
        c.line([x, x], [base - 55, y - 12],
               MUTED, lw=3, alpha=0.22 * alpha)
    c.line([100, 940], [base - 55, base - 55],
           MUTED, lw=2, alpha=0.3 * alpha)


def car(c, u, base=760, color=PINK, alpha=1):
    x, y = position(u, base)
    c.panel(x, y + 30, 92, 44, fill=color,
            alpha=alpha, radius=12, lw=0)
    c.ball(x - 27, y + 6, r=10, color=FG, alpha=alpha)
    c.ball(x + 27, y + 6, r=10, color=FG, alpha=alpha)


def half_clock(c, step, climbing=False):
    """A fixed physical-time scale within each continuous half-ride."""
    start = c.cue(step) + 0.15
    end = c.stop(step) - 0.1
    rate = HALF_TIME / max(end - start, 0.1)
    elapsed = max(0.0, min((c.t - start) * rate, HALF_TIME))
    return physical_u(elapsed + (HALF_TIME if climbing else 0.0))


# ---------------------------------------------------------------- 1 · hook
def hook(c):
    c.heading(520, 1585, "Can it climb\nback up?", size=64)
    track(c)

    # Hold at release throughout the hook and assumptions.
    # The descent begins with "Descending turns..." in the next scene.
    car(c, 0.0)

    a = c.appear(1, 0.1)
    c.text(520, 1360, "Stored in height", size=40,
           color=GREEN, weight="bold", alpha=a)
    c.arrow(100, 770, 100, 1105, GREEN, lw=5, alpha=a)

    b = c.appear(2, 0.1)
    c.text(520, 630, "Ideal ride: no friction or air drag",
           size=30, color=MUTED, alpha=b)


# ---------------------------------------------------------------- 2 · energy exchange
def exchange(c):
    u = half_clock(c, 0)
    potential = height_fraction(u)
    kinetic = 1 - potential

    # Equal scales make conservation visually explicit.
    for x, label, fraction, color in (
        (300, "Potential", potential, GREEN),
        (740, "Kinetic", kinetic, PINK),
    ):
        c.panel(x, 1445, 200, 290, edge=MUTED, lw=2)
        c.rect(x - 76, 1320, 152, 250 * fraction, color, 0.9)
        c.text(x, 1255, label, size=34, color=color)

    track(c)
    car(c, u)

    a = c.appear(1, 0.1)
    c.text(520, 1020, "Maximum speed", size=35,
           color=PINK, weight="bold", alpha=a)

    b = c.appear(2, 0.1)
    c.panel(520, 630, 810, 95, edge=YELLOW, alpha=b)
    c.text(520, 630, r"$E_{\mathrm{potential}} + E_{\mathrm{kinetic}} = \mathrm{constant}$",
           size=35, color=YELLOW, alpha=b)


# ---------------------------------------------------------------- 3 · numerical test
def numbers(c):
    a = c.appear(0, 0.1)
    c.text(520, 1535, r"$mg\,\Delta h = \frac{1}{2}mv^2$",
           size=52, alpha=a)
    c.text(520, 1440, r"$v = \sqrt{2g\,\Delta h}$",
           size=58, color=YELLOW, alpha=a)
    c.text(520, 1360, f"g ≈ {FACTS['g']} m/s² (gravity)",
           size=28, color=GREEN, alpha=a)

    b = c.appear(1, 0.1)
    c.panel(520, 1260, 860, 115, edge=YELLOW, alpha=b)
    c.text(520, 1260,
           f"Drop {FACTS['height']} m  →  Speed ≈ {FACTS['speed']} m/s",
           size=34, color=YELLOW, alpha=b)

    track(c)
    u = half_clock(c, 1)
    car(c, u)

    d = c.appear(2, 0.1)
    c.text(520, 635, "Same drop → same speed,\nregardless of mass",
           size=31, color=FG, ha="center", alpha=d)
    for x in (325, 665):
        c.ring(x, 1535, 36, PINK, lw=3, alpha=d)


# ---------------------------------------------------------------- 4 · takeaway and real-world limit
def outro(c):
    c.heading(520, 1580, "Height becomes speed.\nSpeed becomes height.", size=52)

    track(c, base=850)
    u = half_clock(c, 0, climbing=True)

    # Keep the ideal result visible when introducing real losses.
    ideal_alpha = 1 - 0.55 * c.appear(1, 0.1)
    car(c, u, base=850, alpha=ideal_alpha)

    a = c.appear(0, 0.2)
    c.line([130, 920], [1265, 1265], GREEN, lw=2,
           alpha=0.55 * a, dash=(5, 5))
    c.text(520, 1340, "Ideal: original height", size=34,
           color=GREEN, alpha=a)

    # A schematic lower return height, not a numerical loss prediction.
    b = c.appear(1, 0.1)
    car(c, 0.88, base=850, color=PINK, alpha=b)
    c.text(520, 730, "Real ride: energy spreads\ninto heat and sound",
           size=31, color=ORANGE, ha="center", alpha=b)

    f = c.appear(2, 0.0)
    c.panel(520, 610, 620, 90, fill=PINK, radius=40, alpha=f)
    c.text(520, 610, "Follow for more physics", size=35,
           color=FG, weight="bold", alpha=f)


# ---------------------------------------------------------------- narration
SCENES = [
    Scene(hook, header=None, steps=[
        Step("Can this coaster climb back up?",
             pause=0.25),
        Step("At the top, gravitational potential energy is stored because of height.",
             sfx=[("note", 0.15, {"n": 3})]),
        Step("Release it from rest, with no friction or air resistance.",
             pause=0.6),
    ]),
    Scene(exchange, header="Energy changes form", steps=[
        Step("Descending turns gravitational potential energy into kinetic energy, the energy of motion.",
             pause=0.7, sfx=[("whoosh", 0.15)]),
        Step("At the bottom, speed peaks while gravitational potential energy is lowest.",
             pause=0.35),
        Step("Their sum stays constant throughout the ride.",
             pause=0.45, sfx=[("chime", 0.2, {"n": 4})]),
    ]),
    Scene(numbers, header="Test the speed", steps=[
        Step("Energy conservation gives speed as the square root of twice g times the vertical drop.",
             sub="Energy conservation gives v = √(2gΔh).",
             pause=0.4),
        Step("A drop of {height_words} meters gives about {speed_words} meters per second.",
             sub="A drop of {height} m gives about {speed} m/s.",
             pause=0.7, sfx=[("whoosh", 0.15)]),
        Step("Mass cancels, so heavier cars reach the same ideal speed.",
             pause=0.35, sfx=[("pop", 0.2)]),
    ]),
    Scene(outro, header=None, steps=[
        Step("Climbing converts kinetic energy back into gravitational potential energy, restoring the original height.",
             pause=0.7, sfx=[("whoosh", 0.15)]),
        Step("Real coasters lose mechanical energy to heat and sound, so they need added energy.",
             pause=0.4),
        Step("Follow for more physics like this.",
             pause=0.7, sfx=[("chime", 0.1, {"n": 3})]),
    ]),
]
