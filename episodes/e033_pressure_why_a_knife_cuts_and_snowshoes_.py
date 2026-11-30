from engine.style import *

TOPIC = "Pressure"
TITLE = "Why do snowshoes sink less? #physics #shorts"
DESCRIPTION = (
    "A knife and a snowshoe use the same physics in opposite ways: "
    "average pressure is force divided by contact area."
)
TAGS = ["physics", "pressure", "force", "snowshoes", "science", "everyday physics"]

# ---------------------------------------------------------------- physics
WEIGHT = 600.0
BOOT_AREA = 0.03                 # combined contact area of both boots, m²
SNOW_AREA = 0.30                 # combined contact area of both snowshoes, m²
BOOT_PRESSURE = WEIGHT / BOOT_AREA
SNOW_PRESSURE = WEIGHT / SNOW_AREA
AREA_RATIO = SNOW_AREA / BOOT_AREA


def spoken_integer(value):
    n = int(round(value))
    small = [
        "zero", "one", "two", "three", "four", "five", "six", "seven",
        "eight", "nine", "ten", "eleven", "twelve", "thirteen",
        "fourteen", "fifteen", "sixteen", "seventeen", "eighteen",
        "nineteen",
    ]
    tens = [
        "", "", "twenty", "thirty", "forty", "fifty",
        "sixty", "seventy", "eighty", "ninety",
    ]
    if n < 20:
        return small[n]
    if n < 100:
        return tens[n // 10] + (" " + small[n % 10] if n % 10 else "")
    if n < 1000:
        return small[n // 100] + " hundred" + (
            " " + spoken_integer(n % 100) if n % 100 else ""
        )
    return spoken_integer(n // 1000) + " thousand" + (
        " " + spoken_integer(n % 1000) if n % 1000 else ""
    )


FACTS = {
    "force": f"{WEIGHT:.0f}",
    "force_words": spoken_integer(WEIGHT),
    "boot_area": f"{BOOT_AREA:.2f}",
    "snow_area": f"{SNOW_AREA:.2f}",
    "boot_pressure": f"{BOOT_PRESSURE:,.0f}",
    "snow_pressure": f"{SNOW_PRESSURE:,.0f}",
    "boot_words": spoken_integer(BOOT_PRESSURE),
    "snow_words": spoken_integer(SNOW_PRESSURE),
    "ratio": f"{AREA_RATIO:.0f}",
    "ratio_words": spoken_integer(AREA_RATIO),
}


# ---------------------------------------------------------------- shared drawings
def snow_surface(c, x0, x1, y, alpha=1):
    c.line([x0, x1], [y, y], BLUE, lw=5, alpha=alpha)
    for x in np.linspace(x0 + 20, x1 - 20, 9):
        c.line([x - 10, x + 10], [y - 30, y - 30],
               BLUE, lw=3, alpha=0.35 * alpha)


def blade(c, x, tip_y, width=160, height=280, alpha=1):
    c.polygon([
        (x - width / 2, tip_y + height),
        (x + width / 2, tip_y + height),
        (x + 5, tip_y),
        (x - 5, tip_y),
    ], FG, alpha)
    c.line([x - 5, x + 5], [tip_y, tip_y],
           YELLOW, lw=6, alpha=alpha)


# ---------------------------------------------------------------- 1 · hook
def hook(c):
    c.heading(510, 1650, "Why do snowshoes\nsink less?", size=62)

    # Strong, fully visible thumbnail: sharp edge versus broad support.
    c.panel(280, 1135, 390, 650, edge=MUTED)
    c.panel(740, 1135, 390, 650, edge=BLUE)

    c.rect(140, 885, 280, 130, ORANGE, 0.7)
    blade(c, 280, 1015, width=155, height=265)
    c.arrow(280, 1415, 280, 1325, GREEN, lw=7)
    c.text(280, 750, "TINY CONTACT", size=29, color=YELLOW)

    snow_surface(c, 565, 915, 1000)
    c.panel(740, 1020, 300, 45, edge=BLUE, fill=BLUE, radius=20)
    c.panel(740, 1080, 145, 85, edge=FG, radius=20)
    c.arrow(740, 1415, 740, 1230, GREEN, lw=7)
    c.text(740, 750, "WIDE CONTACT", size=29, color=BLUE)

    a = c.appear(1, 0.15, 0.5)
    c.ring(280, 1015, 40, YELLOW, lw=4, alpha=a)
    c.text(510, 650, "Same idea. Opposite goals.",
           size=36, color=FG, alpha=a)


# ---------------------------------------------------------------- 2 · pressure
def pressure(c):
    c.text(510, 1530, "Same downward force", size=36, color=GREEN)

    # Contact strips are schematic cross-sections.
    c.rect(150, 980, 720, 110, ORANGE, 0.22)
    c.line([150, 870], [1090, 1090], ORANGE, lw=4)

    for x in (300, 720):
        c.arrow(x, 1440, x, 1210, GREEN, lw=9)

    c.panel(300, 1120, 100, 60, edge=PINK, fill=PINK, radius=10)
    wide = c.appear(1, 0.15, 0.8)
    c.panel(720, 1120, lerp(220, 340, wide), 60,
            edge=PINK, fill=PINK, radius=10)

    a = c.appear(0, 0.1, 0.5)
    c.text(300, 925, "Small area", size=32, alpha=a)
    c.text(720, 925, "Large area", size=32, alpha=a)

    b = c.appear(1, 0.25, 0.6)
    c.text(300, 850, "HIGH pressure", size=31, color=YELLOW, alpha=b)
    c.text(720, 850, "LOW pressure", size=31, color=BLUE, alpha=b)

    for x in (275, 300, 325):
        c.arrow(x, 1080, x, 990, YELLOW, lw=5, alpha=b, head=0.7)
    for x in (590, 655, 720, 785, 850):
        c.arrow(x, 1080, x, 1040, BLUE, lw=4, alpha=b, head=0.6)

    f = c.appear(2, 0.1, 0.6)
    c.panel(510, 680, 760, 170, edge=YELLOW, alpha=f)
    c.text(510, 685, r"$p_{\mathrm{avg}}=\frac{F}{A}$",
           size=58, color=YELLOW, alpha=f)


# ---------------------------------------------------------------- 3 · cutting
def cutting(c):
    c.text(510, 1535, "Your push", size=36, color=GREEN)
    c.arrow(510, 1470, 510, 1340, GREEN, lw=9)

    c.rect(190, 800, 640, 270, ORANGE, 0.5)
    c.line([190, 830], [830, 830], ORANGE, lw=5)
    c.text(510, 720, "Material", size=32, color=ORANGE)

    # Constant-speed blade motion during the second sentence.
    start = c.cue(1) + 0.3
    finish = start + 1.6
    p = c.lin(start, finish)
    tip_y = 1070 - 145 * p

    if p > 0:
        c.polygon([
            (510, tip_y),
            (475, 1072),
            (545, 1072),
        ], BG, 1)

    blade(c, 510, tip_y, width=200, height=270)
    a = c.appear(0, 0.2, 0.6)
    c.ring(510, tip_y, 40, YELLOW, lw=4, alpha=a)
    c.line([555, 650, 650, 675], [tip_y, tip_y, 1190, 1190],
           YELLOW, lw=3, alpha=a)
    c.text(800, 1220, "Tiny contact", size=30, color=YELLOW, alpha=a)
    c.text(800, 1165, "High local stress", size=27, color=YELLOW, alpha=a)


# ---------------------------------------------------------------- 4 · real numbers
def comparison(c):
    c.text(510, 1545, "Standing still, weight shared evenly",
           size=31, color=MUTED)
    c.text(510, 1475, FACTS["force"] + " N total",
           size=42, color=GREEN, weight="bold")

    boots = c.appear(1, 0.1, 0.6)
    shoes = c.appear(2, 0.1, 0.7)

    for x, label, a in [(280, "BOOTS", boots), (740, "SNOWSHOES", shoes)]:
        c.panel(x, 1120, 410, 580, edge=BLUE, alpha=0.3 + 0.7 * a)
        c.text(x, 1380, label, size=31, color=BLUE, alpha=0.4 + 0.6 * a)

    # Top views: each snowshoe has exactly ten times the drawn boot area.
    for dx in (-70, 70):
        c.rect(280 + dx - 30, 1155, 60, 70, PINK, boots)
        c.rect(740 + dx - 60, 965, 120, 350, BLUE, shoes)
        c.rect(740 + dx - 30, 1105, 60, 70, PINK, shoes)

    c.text(280, 915, FACTS["boot_area"] + " m² total",
           size=30, alpha=boots)
    c.text(740, 915, FACTS["snow_area"] + " m² total",
           size=30, alpha=shoes)

    c.text(280, 755, FACTS["boot_pressure"] + " Pa",
           size=44, color=YELLOW, weight="bold", alpha=boots)
    c.text(740, 755, FACTS["snow_pressure"] + " Pa",
           size=44, color=BLUE, weight="bold", alpha=shoes)

    c.text(510, 625,
           FACTS["ratio"] + "× the area  →  pressure ÷ " + FACTS["ratio"],
           size=35, color=YELLOW, alpha=shoes)


# ---------------------------------------------------------------- 5 · takeaway
def outro(c):
    c.heading(510, 1615, "Same force.\nDifferent pressure.", size=60)

    a = c.appear(0, 0.1, 0.6)
    snow_surface(c, 240, 780, 1280, alpha=a)
    sink = c.lin(c.cue(0) + 0.5, c.cue(0) + 1.8)
    c.panel(510, 1305 - 45 * sink, 370, 45,
            edge=BLUE, fill=BLUE, alpha=a, radius=20)
    c.text(510, 1150, "Snow strength matters too",
           size=32, color=MUTED, alpha=a)

    b = c.appear(1, 0.1, 0.6)
    c.text(510, 995, "Small area → concentrated force",
           size=36, color=YELLOW, alpha=b)
    c.text(510, 905, "Large area → spread-out force",
           size=36, color=BLUE, alpha=b)

    f = c.appear(2, 0.1, 0.5)
    c.panel(510, 700, 650, 125, fill=PINK, alpha=f, radius=50)
    c.text(510, 700, "Follow for more physics",
           size=38, color=FG, weight="bold", alpha=f)


# ---------------------------------------------------------------- narration
SCENES = [
    Scene(hook, header=None, steps=[
        Step("Why do snowshoes sink less?"),
        Step(
            "The same physics explains why a sharp knife cuts better than a blunt one.",
            pause=0.4,
            sfx=[("pop", 0.2)],
        ),
    ]),
    Scene(pressure, header="Force over area", steps=[
        Step("Pressure is force spread over contact area.", pause=0.3),
        Step(
            "Keep the force fixed, and a smaller area means greater average pressure.",
            pause=0.7,
            sfx=[("whoosh", 0.2)],
        ),
        Step(
            "In symbols, pressure equals force divided by area.",
            sub="Average pressure: p = F / A.",
            pause=0.4,
            sfx=[("note", 0.2, {"n": 3})],
        ),
    ]),
    Scene(cutting, header="At the knife edge", steps=[
        Step(
            "A narrow knife edge concentrates your push onto a tiny strip.",
            pause=0.3,
        ),
        Step(
            "That high local stress helps the blade start a cut.",
            pause=0.8,
            sfx=[("whoosh", 0.3)],
        ),
    ]),
    Scene(comparison, header="Boots versus snowshoes", steps=[
        Step(
            "Suppose your weight is {force_words} newtons, shared evenly across both feet.",
            sub="Standing still: {force} N, shared evenly across both feet.",
            pause=0.3,
        ),
        Step(
            "These boots produce {boot_words} pascals of average pressure.",
            sub="Boots: {force} N ÷ {boot_area} m² = {boot_pressure} Pa.",
            pause=0.6,
            sfx=[("pop", 0.2, {"n": 2})],
        ),
        Step(
            "Snowshoes cover {ratio_words} times the area, reducing that to {snow_words} pascals.",
            sub="Snowshoes: {ratio}× the area → {snow_pressure} Pa.",
            pause=0.8,
            sfx=[("chime", 0.3, {"n": 5})],
        ),
    ]),
    Scene(outro, header=None, steps=[
        Step(
            "Snow strength still matters, so even snowshoes can sink.",
            pause=0.3,
        ),
        Step(
            "Small area concentrates force; large area spreads it out.",
            pause=0.5,
        ),
        Step(
            "Follow for more physics like this.",
            pause=0.7,
            sfx=[("chime", 0.15, {"n": 3})],
        ),
    ]),
]
