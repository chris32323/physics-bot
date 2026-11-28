from engine.style import *

TOPIC = "Momentum"
TITLE = "Why is a truck harder to stop? #physics #shorts"
DESCRIPTION = (
    "A loaded truck carries more momentum than a car at the same speed. "
    "Compare their stopping times under equal braking forces, then see why real brakes matter."
)
TAGS = ["physics", "momentum", "trucks", "braking", "science"]

# ---------------------------------------------------------------- physics
CAR_MASS = 1500.0
TRUCK_MASS = 12000.0
SPEED = 20.0
BRAKE_FORCE = 6000.0

RATIO = TRUCK_MASS / CAR_MASS
CAR_P = CAR_MASS * SPEED
TRUCK_P = TRUCK_MASS * SPEED
CAR_TIME = CAR_P / BRAKE_FORCE
TRUCK_TIME = TRUCK_P / BRAKE_FORCE


def stop_distance(mass):
    return mass * SPEED ** 2 / (2 * BRAKE_FORCE)


FACTS = {
    "ratio": f"{RATIO:.0f}",
    "speed": f"{SPEED:.0f}",
    "tc": f"{CAR_TIME:.0f}",
    "tt": f"{TRUCK_TIME:.0f}",
    "car_mass": f"{CAR_MASS:,.0f}",
    "truck_mass": f"{TRUCK_MASS:,.0f}",
    "car_p": f"{CAR_P:,.0f}",
    "truck_p": f"{TRUCK_P:,.0f}",
    "force": f"{BRAKE_FORCE:,.0f}",
}

# ---------------------------------------------------------------- shared drawings
def vehicle(c, x, y, truck=False, scale=1.0, alpha=1.0):
    """Vehicle facing right; x is its centre, y its wheel baseline."""
    s = scale
    if truck:
        c.panel(x - 35*s, y + 83*s, 190*s, 122*s,
                fill=PINK, radius=12*s, alpha=alpha)
        c.panel(x + 100*s, y + 57*s, 80*s, 86*s,
                fill=PINK, radius=12*s, alpha=alpha)
        c.rect(x + 86*s, y + 65*s, 36*s, 30*s, BG, alpha)
        wheels = (-92, -25, 100)
    else:
        c.panel(x, y + 40*s, 174*s, 58*s,
                fill=PINK, radius=18*s, alpha=alpha)
        c.polygon([
            (x - 53*s, y + 62*s),
            (x - 24*s, y + 107*s),
            (x + 36*s, y + 107*s),
            (x + 65*s, y + 62*s),
        ], PINK, alpha)
        c.polygon([
            (x - 29*s, y + 70*s),
            (x - 12*s, y + 96*s),
            (x + 27*s, y + 96*s),
            (x + 44*s, y + 70*s),
        ], BG, alpha)
        wheels = (-53, 53)
    for dx in wheels:
        c.ball(x + dx*s, y + 16*s, r=23*s, color=BG, alpha=alpha)
        c.ring(x + dx*s, y + 16*s, 17*s, FG, lw=3, alpha=alpha)


def momentum_bar(c, x, y, width, label, alpha=1.0):
    c.panel(x + width/2, y, width, 44,
            fill=YELLOW, radius=12, alpha=alpha)
    c.text(150, y + 58, label, size=30, color=FG,
           ha="left", alpha=alpha)


# ---------------------------------------------------------------- 1 · hook
def hook(c):
    c.heading(520, 1640, "Why harder\nto stop?", size=64)

    # A complete comparison is visible on the very first frame.
    c.ground(1210, 100, 960)
    c.ground(850, 100, 960)
    vehicle(c, 540, 1210, scale=1.25)
    vehicle(c, 540, 850, truck=True, scale=1.25)

    c.arrow(140, 1330, 300, 1330, BLUE, lw=7)
    c.arrow(140, 1010, 300, 1010, BLUE, lw=7)
    c.text(790, 1310, "CAR", size=32, color=MUTED)
    c.text(790, 1020, "LOADED\nTRUCK", size=32, color=MUTED)

    a = c.appear(1, 0.1)
    c.text(520, 690, "Same speed. Different momentum.",
           size=36, color=YELLOW, alpha=a)


# ---------------------------------------------------------------- 2 · momentum
def momentum(c):
    c.text(520, 1550, r"$p = m\,v$", size=64, color=YELLOW,
           alpha=c.appear(0))
    c.text(520, 1450, "momentum = mass × velocity",
           size=34, alpha=c.appear(0, 0.25))

    vehicle(c, 285, 1180, scale=0.95)
    vehicle(c, 725, 1180, truck=True, scale=0.95)

    a = c.appear(1, 0.1)
    c.text(285, 1100, FACTS["car_mass"] + " kg",
           size=32, alpha=a)
    c.text(725, 1100, FACTS["truck_mass"] + " kg",
           size=32, alpha=a)
    c.text(520, 1005, "Same velocity",
           size=30, color=BLUE, alpha=a)

    b = c.appear(2, 0.1, 0.7)
    momentum_bar(c, 150, 855, 640/RATIO, "Car momentum", b)
    momentum_bar(c, 150, 690, 640, "Truck momentum", b)
    c.text(890, 690, "×" + FACTS["ratio"],
           size=42, color=YELLOW, alpha=b)


# ---------------------------------------------------------------- 3 · force over time
def braking(c):
    a = c.appear(0)
    c.text(520, 1530, r"$|\Delta p| = F\,\Delta t$",
           size=62, color=YELLOW, alpha=a)
    c.text(520, 1420, "Constant net braking force",
           size=32, color=GREEN, alpha=a)

    vehicle(c, 650, 1120, truck=True, scale=1.25)
    c.ground(1120, 100, 960)
    c.arrow(480, 1190, 210, 1190, GREEN, lw=9, alpha=a)
    c.text(315, 1300, "Braking force",
           size=30, color=GREEN, alpha=a)

    b = c.appear(1, 0.1)
    c.panel(520, 870, 820, 190, edge=YELLOW, alpha=b)
    c.text(520, 915, "Same force + more momentum",
           size=36, alpha=b)
    c.text(520, 825, "More stopping time",
           size=42, color=YELLOW, alpha=b)


# ---------------------------------------------------------------- 4 · numerical test
TRACK_X = 150.0
TRACK_SCALE = 1.72


def test_clock(tm):
    launch = tm.cue(1) + 0.1
    finish = tm.voice(2)[1] + 0.35
    rate = TRUCK_TIME / max(finish - launch, 0.5)
    return launch, rate


def position(mass, t):
    stop = mass * SPEED / BRAKE_FORCE
    elapsed = min(max(t, 0.0), stop)
    return SPEED * elapsed - BRAKE_FORCE * elapsed ** 2 / (2 * mass)


def test(c):
    c.text(520, 1550, "Equal braking force",
           size=46, color=GREEN)
    c.text(520, 1460, FACTS["force"] + " N each",
           size=36, color=GREEN)
    c.text(520, 1365, "Initial speed: " + FACTS["speed"] + " m/s",
           size=32, color=BLUE)

    launch, rate = test_clock(c)
    # One shared simulated clock drives both vehicles and their stopping labels.
    physical_t = min(TRUCK_TIME, max(0.0, c.t - launch) * rate)
    # Truncate rather than round so the display never reaches a stop time early.
    displayed_t = math.floor(physical_t * 10) / 10

    for mass, y, is_truck, label, stop_t, value in [
        (CAR_MASS, 1110, False, "Car", CAR_TIME, FACTS["tc"]),
        (TRUCK_MASS, 790, True, "Truck", TRUCK_TIME, FACTS["tt"]),
    ]:
        c.ground(y, 95, 970)
        x = TRACK_X + TRACK_SCALE * position(mass, physical_t)
        if x > TRACK_X:
            c.line([TRACK_X, x], [y - 16, y - 16],
                   color=YELLOW, lw=5, alpha=0.65)
        vehicle(c, x, y, truck=is_truck, scale=0.68)
        c.text(130, y + 175, label, size=32,
               color=MUTED, ha="left")

        if physical_t >= stop_t:
            c.text(720, y + 175, "Stopped: " + value + " s",
                   size=36, color=YELLOW)

    c.panel(520, 695, 800, 130, edge=YELLOW)
    c.text(520, 720, f"Simulated time: {displayed_t:.1f} s",
           size=38, color=YELLOW, weight="bold")
    c.text(520, 665, "Time sped up • shared clock",
           size=28, color=FG)

    c.text(520, 610, "Idealized comparison • constant net force",
           size=26, color=MUTED)


def test_sounds(tm):
    launch, rate = test_clock(tm)
    return [
        ("whoosh", launch, {}),
        ("note", launch + CAR_TIME / rate, {"n": 3}),
        ("chime", launch + TRUCK_TIME / rate, {"n": 3}),
    ]


# ---------------------------------------------------------------- 5 · takeaway
def outro(c):
    a = c.appear(0)
    c.heading(520, 1600, "Real brakes matter", size=54, alpha=a)
    c.text(520, 1480, "Brake strength • tires • road grip",
           size=32, color=MUTED, alpha=a)

    b = c.appear(1, 0.1)
    c.panel(520, 1160, 830, 390, edge=YELLOW, alpha=b)
    c.heading(520, 1270, "More momentum", size=54,
              color=YELLOW, alpha=b)
    c.text(520, 1150, "More braking force", size=40,
           color=GREEN, alpha=b)
    c.text(520, 1060, "or more time — or both", size=38, alpha=b)

    d = c.appear(2)
    c.panel(520, 770, 650, 130, fill=PINK, radius=55, alpha=d)
    c.text(520, 770, "Follow for more physics",
           size=38, weight="bold", alpha=d)


# ---------------------------------------------------------------- narration
SCENES = [
    Scene(hook, header=None, steps=[
        Step("Why is a truck harder to stop?"),
        Step("At the same speed, a loaded truck carries much more momentum.",
             pause=0.4),
    ]),
    Scene(momentum, header="Mass in motion", steps=[
        Step("Momentum is mass times velocity, so more mass means more momentum at the same velocity.",
             sub="Momentum is p = mv: more mass means more momentum at the same velocity.",
             pause=0.3),
        Step("Our truck has {ratio} times the car's mass.",
             pause=0.3, sfx=[("pop", 0.2)]),
        Step("So it also has {ratio} times the momentum.",
             pause=0.7, sfx=[("note", 0.3, {"n": 4})]),
    ]),
    Scene(braking, header="Removing momentum", steps=[
        Step("Braking removes momentum by applying a force over time.",
             pause=0.4),
        Step("With the same constant braking force, greater momentum takes longer to remove.",
             pause=0.6),
    ]),
    Scene(test, header="Same-force test", sounds=test_sounds, steps=[
        Step("Start both at {speed} meters per second, and apply equal braking forces.",
             sub="Start both at {speed} m/s, and apply equal braking forces.",
             pause=0.3),
        Step("The car stops in {tc} seconds.",
             pause=0.8),
        Step("The truck needs {tt} seconds under that same force.",
             pause=0.9),
    ]),
    Scene(outro, header=None, steps=[
        Step("Real trucks have stronger brakes, and road grip matters too."),
        Step("More momentum needs more braking force, more time, or both.",
             pause=0.4),
        Step("Follow for more physics like this.",
             pause=0.6, sfx=[("chime", 0.1, {"n": 4})]),
    ]),
]
