from engine.style import *

TOPIC = "Hot Air Balloons"
TITLE = "Why hot air balloons rise #physics #shorts"
DESCRIPTION = (
    "Heating air lowers its density when pressure stays nearly constant. "
    "See how that creates lifting capacity for a hot air balloon."
)
TAGS = ["physics", "density", "hot air balloon", "ideal gas", "science"]

# ---------------------------------------------------------------- physics
EPISODE = 34
VOLUME = 2500.0
COLD_C = 20.0
HOT_C = 100.0
KELVIN_OFFSET = 273.15
RHO_OUT = 1.20

COLD_K = COLD_C + KELVIN_OFFSET
HOT_K = HOT_C + KELVIN_OFFSET
RHO_IN = RHO_OUT * COLD_K / HOT_K
MASS_COLD = VOLUME * RHO_OUT
MASS_HOT = VOLUME * RHO_IN
SAVING = MASS_COLD - MASS_HOT

FACTS = {
    "volume": f"{VOLUME:,.0f}",
    "cold": f"{COLD_C:.0f}",
    "hot": f"{HOT_C:.0f}",
    "rho_out": f"{RHO_OUT:.2f}",
    "rho_in": f"{RHO_IN:.2f}",
    "mass_cold": f"{MASS_COLD:,.0f}",
    "mass_hot": f"{MASS_HOT:,.0f}",
    "saving": f"{SAVING:,.0f}",
}


# ---------------------------------------------------------------- drawing helpers
def balloon(c, x, y, scale=1.0, alpha=1.0):
    """Envelope centre at x, y; open throat and basket below."""
    angles = np.linspace(0, 2 * math.pi, 64)
    points = []
    for a in angles:
        taper = 0.82 + 0.18 * math.cos(a)
        points.append((
            x + 210 * scale * math.sin(a) * taper,
            y + 270 * scale * math.cos(a),
        ))
    c.polygon(points, PINK, alpha)
    c.line(
        [x - 45 * scale, x + 45 * scale],
        [y - 245 * scale, y - 245 * scale],
        color=BG, lw=12 * scale, alpha=alpha,
    )
    for side in (-1, 1):
        c.line(
            [x + side * 45 * scale, x + side * 58 * scale],
            [y - 250 * scale, y - 350 * scale],
            color=MUTED, lw=4, alpha=alpha,
        )
    c.panel(
        x, y - 380 * scale, 145 * scale, 82 * scale,
        edge=ORANGE, fill=PANEL, radius=14, alpha=alpha,
    )


def reflected(q):
    return 1.0 - abs((q % 2.0) - 1.0)


def particles(c, cx, cy, width, height, count, clock, speed, color, alpha=1.0):
    for i in range(count):
        px = reflected(i * 0.618 + clock * speed * (0.19 + 0.013 * (i % 5)))
        py = reflected(i * 0.377 + clock * speed * (0.16 + 0.017 * (i % 7)))
        c.dot(
            cx - width / 2 + px * width,
            cy - height / 2 + py * height,
            7, color, alpha,
        )


# ---------------------------------------------------------------- 1: hook
def hook(c):
    c.heading(520, 1660, "Air can lift this?", size=62)

    rise = c.ramp(c.cue(1), c.stop(1))
    balloon(c, 500, 1240 + 80 * rise, scale=1.05)

    # Strong thumbnail image: large balloon and a clear upward arrow.
    c.arrow(820, 1010, 820, 1410, GREEN, lw=12)
    c.text(820, 950, "RISE", size=34, color=GREEN, weight="bold")

    a = c.appear(1, 0.15)
    c.panel(510, 650, 790, 110, edge=YELLOW, alpha=a)
    c.text(510, 650, "Less mass in the same space", size=35, color=YELLOW, alpha=a)


# ---------------------------------------------------------------- 2: pressure, heat, escape
def mechanism(c):
    c.text(510, 1520, "Open below → nearly equal pressure", size=34)

    c.panel(510, 1160, 590, 470, edge=PINK, radius=80)
    # A visible opening interrupts the lower boundary.
    c.line([460, 560], [925, 925], color=BG, lw=16)
    c.line([460, 460], [925, 875], color=PINK, lw=4)
    c.line([560, 560], [925, 875], color=PINK, lw=4)

    heat = c.appear(1, 0.1, 1.2)
    clock = max(0.0, c.t - c.cue(0))
    speed = lerp(1.0, math.sqrt(HOT_K / COLD_K), heat)
    count = 32
    final_count = round(count * COLD_K / HOT_K)

    # Molecules disappear from the container only while their outgoing
    # counterparts traverse the open throat.
    for i in range(count):
        escaping = i >= final_count
        index = i - final_count
        start = c.cue(1) + 0.25 + max(index, 0) * 0.18
        exit_progress = c.lin(start, start + 1.1) if escaping else 0.0
        inside_alpha = 1.0 - exit_progress
        px = reflected(i * 0.618 + clock * speed * 0.22)
        py = reflected(i * 0.377 + clock * speed * 0.19)
        c.dot(
            250 + px * 520, 970 + py * 380,
            8, ORANGE if heat > 0.4 else BLUE, inside_alpha,
        )
        if escaping and 0 < exit_progress < 1:
            c.dot(
                480 + (index % 3) * 25,
                960 - 200 * exit_progress,
                8, ORANGE, math.sin(math.pi * exit_progress),
            )

    c.arrow(350, 780, 350, 910, ORANGE, lw=7, alpha=heat)
    c.text(350, 720, "HEAT", size=30, color=ORANGE, alpha=heat)

    a = c.appear(2, 0.1)
    c.text(650, 800, "Same volume", size=36, alpha=a)
    c.text(650, 725, "Less air mass", size=36, color=YELLOW, alpha=a)
    c.text(510, 615, r"$\rho = m/V$", size=48, color=YELLOW, alpha=a)


# ---------------------------------------------------------------- 3: numerical test
def numbers(c):
    a = c.appear(0, 0.1)
    c.heading(510, 1530, FACTS["volume"] + " m³", size=60, color=YELLOW, alpha=a)
    c.text(510, 1450, "Same balloon volume", size=30, color=MUTED, alpha=a)

    temp_a = c.appear(1, 0.1)
    for x, temp, color in (
        (295, FACTS["cold"], BLUE),
        (745, FACTS["hot"], ORANGE),
    ):
        c.panel(x, 1160, 370, 370, edge=color, alpha=temp_a)
        c.text(x, 1300, temp + "°C", size=44, color=color, alpha=temp_a)

    clock = max(0.0, c.t - c.cue(1))
    particles(c, 295, 1130, 295, 220, 30, clock, 1.0, BLUE, temp_a)
    particles(
        c, 745, 1130, 295, 220,
        round(30 * RHO_IN / RHO_OUT),
        clock, math.sqrt(HOT_K / COLD_K), ORANGE, temp_a,
    )

    c.text(295, 905, FACTS["mass_cold"] + " kg", size=36, color=BLUE, alpha=temp_a)
    c.text(745, 905, FACTS["mass_hot"] + " kg", size=36, color=ORANGE, alpha=temp_a)

    result = c.appear(2, 0.15)
    c.panel(510, 755, 800, 130, edge=YELLOW, alpha=result, glow=True)
    c.text(
        510, 755, FACTS["saving"] + " kg less air",
        size=44, color=YELLOW, weight="bold", alpha=result,
    )
    c.text(
        510, 615,
        "Outside density: " + FACTS["rho_out"] + " kg/m³",
        size=28, color=MUTED, alpha=result,
    )


# ---------------------------------------------------------------- 4: buoyancy and what the saving can carry
def lift(c):
    rise = c.ramp(c.cue(3) + 0.2, c.stop(3))
    balloon(c, 350, 1250 + 105 * rise, scale=0.77)

    buoyancy = c.appear(0, 0.1)
    c.arrow(
        350, 1190 + rise * 105, 350, 1410 + rise * 105,
        GREEN, lw=8, alpha=buoyancy,
    )

    # Explain the upward force before introducing the mass-equivalent budget.
    force_label = buoyancy * (1.0 - c.appear(2, 0.0, 0.3))
    c.text(735, 1440, "Buoyant force", size=36, color=GREEN, alpha=force_label)
    c.text(735, 1360, "Weight of displaced air", size=28, color=GREEN, alpha=force_label)
    c.text(
        735, 1285, FACTS["mass_cold"] + " kg of outside air",
        size=28, color=BLUE, alpha=force_label,
    )

    equation = c.appear(1, 0.1)
    c.panel(510, 765, 870, 270, edge=YELLOW, alpha=equation)
    c.text(
        510, 850,
        FACTS["mass_cold"] + " kg displaced outside air",
        size=32, color=BLUE, alpha=equation,
    )
    c.text(
        510, 765,
        "− " + FACTS["mass_hot"] + " kg inside air",
        size=32, color=ORANGE, alpha=equation,
    )
    c.text(
        510, 680,
        "≈ " + FACTS["saving"] + " kg available for balloon and load",
        size=30, color=YELLOW, weight="bold", alpha=equation,
    )

    budget = c.appear(2, 0.35)
    c.text(735, 1440, "Lift budget", size=36, color=YELLOW, alpha=budget)
    c.text(
        735, 1360, FACTS["saving"] + " kg",
        size=54, color=YELLOW, alpha=budget,
    )
    for i, label in enumerate(("Envelope", "Basket + fuel", "Passengers")):
        row_a = c.appear(2, 0.4 + i * 0.35)
        c.text(735, 1210 - i * 80, label, size=31, alpha=row_a)

    b = c.appear(3, 0.1)
    c.text(
        510, 590, "Carried mass < lift budget → rise",
        size=34, color=GREEN, alpha=b,
    )


# ---------------------------------------------------------------- 5: takeaway
def outro(c):
    c.heading(510, 1620, "Heat lowers density", size=58)
    c.text(510, 1525, "At nearly constant pressure", size=32, color=MUTED)

    rise = c.ramp(c.cue(0), c.stop(0))
    balloon(c, 510, 1180 + 75 * rise, scale=0.72)
    c.arrow(775, 1000, 775, 1300, GREEN, lw=9)

    a = c.appear(1, 0.1)
    c.panel(510, 650, 670, 120, fill=PINK, alpha=a, radius=60)
    c.text(
        510, 650, "Follow for more physics",
        size=38, color=FG, weight="bold", alpha=a,
    )


SCENES = [
    Scene(hook, header=None, steps=[
        Step(
            "How can air lift a balloon?",
            sfx=[("whoosh", 0.1)],
        ),
        Step(
            "The trick is making the air inside less dense.",
            pause=0.6,
        ),
    ]),
    Scene(mechanism, header="Heat changes density", steps=[
        Step(
            "The balloon is open underneath, so inside pressure stays close to outside pressure.",
            pause=0.3,
        ),
        Step(
            "Heating makes molecules move faster, and some air escapes through the opening.",
            pause=0.8,
            sfx=[("whoosh", 0.3)],
        ),
        Step(
            "The remaining air has less mass in the same volume.",
            pause=0.5,
            sfx=[("note", 0.2, {"n": 3})],
        ),
    ]),
    Scene(numbers, header="Try real numbers", steps=[
        Step(
            "Consider a balloon holding {volume} cubic meters of air.",
            sub="Consider a balloon holding {volume} m³ of air.",
            pause=0.3,
        ),
        Step(
            "Warm its air from {cold} to {hot} degrees Celsius, keeping pressure constant.",
            sub="Warm its air from {cold}°C to {hot}°C, keeping pressure constant.",
            pause=0.6,
        ),
        Step(
            "For uniformly heated air, that saves about {saving} kilograms, using the ideal gas model.",
            sub="Uniform heating saves about {saving} kg of air mass, using the ideal gas model.",
            pause=0.8,
            sfx=[("chime", 0.25, {"n": 4})],
        ),
    ]),
    Scene(lift, header="What can it carry?", steps=[
        Step(
            "Surrounding air pushes upward with a buoyant force equal to the weight of displaced outside air.",
            pause=0.4,
        ),
        Step(
            "Subtract the inside air mass, leaving about {saving} kilograms available for balloon and load.",
            sub=(
                "{mass_cold} kg displaced outside air − {mass_hot} kg inside air "
                "≈ {saving} kg available for balloon and load."
            ),
            pause=0.8,
        ),
        Step(
            "That mass saving must support the envelope, basket, fuel, and passengers.",
            pause=0.4,
        ),
        Step(
            "If their combined mass is smaller, the balloon accelerates upward.",
            pause=0.9,
            sfx=[("whoosh", 0.25)],
        ),
    ]),
    Scene(outro, header=None, steps=[
        Step(
            "Heating lowers density, giving the balloon a chance to rise.",
            pause=0.5,
        ),
        Step(
            "Follow for more physics like this.",
            pause=0.7,
            sfx=[("chime", 0.15, {"n": 2})],
        ),
    ]),
]
