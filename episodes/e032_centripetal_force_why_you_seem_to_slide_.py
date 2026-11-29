from engine.style import *

TOPIC = "Centripetal Force"
TITLE = "Why do you slide outward in a turn? #physics #shorts"
DESCRIPTION = (
    "Your body tends to keep moving straight while the car turns. "
    "See why following a curve requires an inward force."
)
TAGS = ["physics", "centripetal force", "inertia", "turning", "science"]

EPISODE = 32

# All numerical claims are calculated here.
MASS = 60.0
SPEED = 10.0
RADIUS = 25.0
FORCE = MASS * SPEED ** 2 / RADIUS
SPEED_FACTOR = 2.0
FAST_FORCE = MASS * (SPEED_FACTOR * SPEED) ** 2 / RADIUS
FORCE_RATIO = FAST_FORCE / FORCE

FACTS = {
    "mass": f"{MASS:.0f}",
    "speed": f"{SPEED:.0f}",
    "radius": f"{RADIUS:.0f}",
    "force": f"{FORCE:.0f}",
    "ratio": f"{FORCE_RATIO:.0f}",
}

# Overhead diagram: the initial velocity points right.
# Increasing the angle turns the car left.
CX, CY, RR = 280, 1150, 400
START_X, START_Y = CX, CY - RR
TURN = math.pi / 2
DEMO_TIME = 4.2


def position(theta):
    return CX + RR * math.cos(theta), CY + RR * math.sin(theta)


def car(c, x, y, heading, alpha=1):
    forward = np.array([math.cos(heading), math.sin(heading)])
    side = np.array([-math.sin(heading), math.cos(heading)])
    center = np.array([x, y])
    corners = [
        center + forward * 73 + side * 44,
        center + forward * 73 - side * 44,
        center - forward * 73 - side * 44,
        center - forward * 73 + side * 44,
    ]
    c.polygon([tuple(p) for p in corners], BLUE, 0.85 * alpha)
    wind = center + forward * 37
    a = wind + side * 31
    b = wind - side * 31
    c.line([a[0], b[0]], [a[1], b[1]], FG, lw=5, alpha=alpha)


def road(c, alpha=1):
    angles = np.linspace(-math.pi / 2, 0, 70)
    for offset in (-76, 76):
        radius = RR + offset
        c.line(
            CX + radius * np.cos(angles),
            CY + radius * np.sin(angles),
            MUTED, lw=3, alpha=0.4 * alpha
        )
    c.line(
        CX + RR * np.cos(angles),
        CY + RR * np.sin(angles),
        BLUE, lw=3, alpha=0.35 * alpha, dash=(6, 7)
    )


# ---------------------------------------------------------------- 1: hook
def hook(c):
    c.heading(510, 1630, "PUSHED OUTWARD?", size=62)
    c.text(510, 1535, "A turn can fool your intuition.", size=34, color=MUTED)
    road(c)

    # A complete, readable diagram is present in the thumbnail.
    q = c.appear(1, 0.15, 2.4)
    angle = -math.pi / 2 + 0.65 + 0.55 * q
    x, y = position(angle)
    car(c, x, y, angle + math.pi / 2)
    c.ball(x, y, r=22)

    c.arrow(START_X + 40, START_Y, 900, START_Y, PINK, lw=6)
    c.text(630, 655, "Without sideways force: straight", size=32, color=PINK)

    c.arrow(x, y + 65, x - 155, y + 120, BLUE, lw=5)
    c.text(360, 1335, "The car turns inward", size=34, color=BLUE,
           alpha=c.appear(1, 0.1))


# ---------------------------------------------------------------- 2: separate the paths
def paths(c):
    supported = c.t >= c.cue(1)
    if supported:
        c.text(510, 1540, "With sideways force", size=39, color=GREEN)
    else:
        c.text(510, 1540, "Imagine no sideways force", size=39, color=YELLOW)
    road(c)

    # Hard cut at the second sentence: reset both objects to the start,
    # then replay the turn as a separate, supported-passenger scenario.
    # No passenger position is interpolated between the two scenarios.
    launch = c.cue(1 if supported else 0) + 0.25
    # Constant physical time scale in each replay: uniform angular motion
    # for the car and uniform straight-line motion for an unsupported passenger.
    elapsed = min(max(c.t - launch, 0), DEMO_TIME)
    omega = TURN / DEMO_TIME
    theta = -math.pi / 2 + omega * elapsed

    x, y = position(theta)
    car(c, x, y, theta + math.pi / 2)

    angles = np.linspace(-math.pi / 2, theta, 60)
    c.line(CX + RR * np.cos(angles), CY + RR * np.sin(angles),
           BLUE, lw=5, alpha=0.8)
    c.text(790, 1240, "Car", size=32, color=BLUE)

    if supported:
        # The passenger stays seated throughout this entire replay.
        passenger_x, passenger_y = x, y
        c.dot(CX, CY, 9, YELLOW, 1)
        c.text(CX, CY + 55, "Turn center", size=29, color=YELLOW)
        c.line([CX, x], [CY, y], MUTED, lw=2,
               alpha=0.5, dash=(5, 5))

        direction_x = (CX - x) / RR
        direction_y = (CY - y) / RR
        c.arrow(
            x, y,
            x + 190 * direction_x,
            y + 190 * direction_y,
            GREEN, lw=7
        )
        c.text(390, 1400, "Following the turn needs a push", size=33,
               color=GREEN, alpha=c.appear(1, 0.0, 0.65))
    else:
        passenger_x = START_X + RR * omega * elapsed
        passenger_y = START_Y
        c.line([START_X, passenger_x], [START_Y, START_Y],
               PINK, lw=5, alpha=0.8)
        c.text(590, 650, "Passenger: straight ahead", size=31, color=PINK)

    c.ball(passenger_x, passenger_y, r=24)


# ---------------------------------------------------------------- 3: identify the real force
def inward(c):
    road(c, alpha=0.65)

    # The passenger now follows the car, with an inward force.
    p = c.lin(c.cue(0) + 0.2, c.cue(0) + 4.2)
    theta = -math.pi / 2 + 0.3 + 0.95 * p
    x, y = position(theta)
    car(c, x, y, theta + math.pi / 2)
    c.ball(x, y, r=24)

    c.dot(CX, CY, 9, YELLOW, 1)
    c.text(CX, CY + 55, "Turn center", size=29, color=YELLOW)
    c.line([CX, x], [CY, y], MUTED, lw=2, alpha=0.5, dash=(5, 5))

    direction_x = (CX - x) / RR
    direction_y = (CY - y) / RR
    a = c.appear(0, 0.15)
    c.arrow(x, y, x + 215 * direction_x, y + 215 * direction_y,
            GREEN, lw=8, alpha=a)

    c.heading(510, 1515, "INWARD NET FORCE", size=53,
              color=GREEN, alpha=a)
    c.text(510, 1420, "“Centripetal” means center-seeking", size=33,
           alpha=c.appear(0, 0.8))
    c.panel(510, 650, 800, 120, edge=GREEN,
            alpha=c.appear(1, 0.1))
    c.text(510, 650, "On your body: seat or belt", size=36,
           color=GREEN, alpha=c.appear(1, 0.1))


# ---------------------------------------------------------------- 4: quantify the force
def numbers(c):
    a = c.appear(0, 0.1)
    c.text(510, 1585, "Constant speed, circular turn", size=32,
           color=MUTED, alpha=a)
    c.text(510, 1460, r"$F_{\mathrm{in}}=\frac{m v^2}{r}$",
           size=64, color=GREEN, alpha=a)

    b = c.appear(1, 0.1)
    c.text(
        510, 1290,
        f"m = {FACTS['mass']} kg     v = {FACTS['speed']} m/s",
        size=37, alpha=b
    )
    c.text(510, 1205, f"Turn radius = {FACTS['radius']} m",
           size=37, alpha=b)

    result = c.appear(1, 1.4)
    c.panel(510, 1030, 730, 180, edge=YELLOW, alpha=result)
    c.heading(510, 1030, f"{FACTS['force']} N inward",
              size=60, color=YELLOW, alpha=result)

    d = c.appear(2, 0.1)
    c.text(510, 865, "Same mass and turn radius", size=30,
           color=MUTED, alpha=d)
    c.text(570, 800, "Required inward force", size=32,
           color=FG, alpha=d)
    c.text(135, 735, "At v", size=30, ha="left", color=GREEN, alpha=d)
    c.text(135, 630, "At 2v", size=30, ha="left", color=YELLOW, alpha=d)

    base_width = 135
    c.rect(300, 715, base_width, 40, GREEN, d)
    growth = c.appear(2, 0.2, 1.1)
    c.rect(300, 610, base_width * lerp(1, FORCE_RATIO, growth),
           40, YELLOW, d)
    c.text(880, 735, "F", size=32, color=GREEN, alpha=d)
    c.text(880, 630, f"{FACTS['ratio']}F",
           size=32, color=YELLOW, alpha=d)


# ---------------------------------------------------------------- 5: takeaway
def outro(c):
    c.heading(510, 1610, "STRAIGHT IS NATURAL.", size=53)
    c.heading(510, 1515, "TURNING NEEDS FORCE.", size=53, color=GREEN)

    road(c, alpha=0.5)
    theta = -0.5
    x, y = position(theta)
    car(c, x, y, theta + math.pi / 2)
    c.ball(x, y, r=24)

    a = c.appear(0, 0.15)
    c.arrow(x, y, x + (CX - x) * 0.55, y + (CY - y) * 0.55,
            GREEN, lw=8, alpha=a)
    c.text(385, 1270, "Real force: inward", size=35, color=GREEN, alpha=a)

    b = c.appear(1, 0.1)
    c.panel(510, 655, 670, 130, fill=PINK, alpha=b, radius=55)
    c.text(510, 655, "Follow for more physics", size=39,
           color=FG, weight="bold", alpha=b)


SCENES = [
    Scene(hook, header=None, steps=[
        Step("Why do turns push you outward?"),
        Step(
            "Your body tends to keep moving straight; an inward force makes it follow the turn.",
            pause=0.5,
            sfx=[("whoosh", 0.15)]
        ),
    ]),
    Scene(paths, header="Separate the paths", steps=[
        Step(
            "Without sideways force, a passenger continues straight while the car turns left.",
            pause=0.9,
            sfx=[("whoosh", 0.25)]
        ),
        Step(
            "The seat must push inward to make your body follow the curve.",
            pause=0.4,
            sfx=[("note", 0.2, {"n": 3})]
        ),
    ]),
    Scene(inward, header="What turns your body?", steps=[
        Step(
            "That inward net force is called centripetal force, not an extra force.",
            pause=0.4
        ),
        Step(
            "On a level road, the seat or belt supplies your body's sideways force.",
            pause=0.3,
            sfx=[("pop", 0.15)]
        ),
    ]),
    Scene(numbers, header="How much force?", steps=[
        Step(
            "For steady speed, force equals mass times speed squared, divided by turn radius.",
            sub="For steady speed: Fᵢₙ = mv²/r.",
            pause=0.4
        ),
        Step(
            "With {mass} kilograms, {speed} meters per second, and {radius} meters, that's {force} newtons inward.",
            sub="With {mass} kg, {speed} m/s, and r = {radius} m: {force} N inward.",
            pause=0.7,
            sfx=[("chime", 1.5, {"n": 4})]
        ),
        Step(
            "Double the speed, and the required force quadruples.",
            sub="Double the speed → {ratio} times the force.",
            pause=0.8,
            sfx=[("note", 0.2, {"n": 6})]
        ),
    ]),
    Scene(outro, header=None, steps=[
        Step(
            "Your body tends to keep moving straight; an inward force makes it follow the turn.",
            pause=0.5
        ),
        Step(
            "Follow for more physics like this.",
            pause=0.7,
            sfx=[("chime", 0.1, {"n": 3})]
        ),
    ]),
]
