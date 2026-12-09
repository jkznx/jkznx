"""Draw the pixel-room banners that open each README section.

Each banner is a 300x60 pixel room in the same palette and scale as
assets/pixel-room.svg (4 screen pixels per art pixel at 1200 wide), with the
same cat showing up in every room. Run from the repository root:

    python scripts/section_rooms.py
"""

from pathlib import Path

LIME = "#B7E778"
LAV = "#AE75DA"
TEAL = "#5fd3c4"
CREAM = "#e9e7df"
GOLD = "#f5d76e"
RED = "#ff5d73"
MUTED = "#8f8a9c"
WOOD = "#5b4a2e"
WOOD_DARK = "#3d3120"
PLUM = "#3a2c45"
PLUM_DARK = "#2b1f33"
METAL = "#2a2f2c"
PANEL = "#121614"
FUR = "#33323d"
NIGHT = "#0f1426"
SKYLINE = "#1b2340"

W, H = 300, 60
FLOOR = 46


def rect(x, y, w, h, fill, extra="", inner=""):
    attrs = f'x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"'
    if extra:
        attrs += " " + extra
    if inner:
        return f"<rect {attrs}>{inner}</rect>"
    return f"<rect {attrs} />"


def blink(dur, values="1;.2;1", attr="opacity", key_times=""):
    kt = f' keyTimes="{key_times}"' if key_times else ""
    return f'<animate attributeName="{attr}" values="{values}"{kt} dur="{dur}" repeatCount="indefinite" />'


def rise(x, y, dur, height=4):
    """A wisp of steam or smoke that floats up and fades."""
    return rect(
        x, y, 1, 2, CREAM, 'fill-opacity=".35"',
        f'<animate attributeName="y" values="{y};{y - height};{y}" dur="{dur}" repeatCount="indefinite" />'
        + blink(dur, "0;1;0"),
    )


def shell(caption):
    """Wall, floor planks and the little terminal caption in the corner."""
    out = [
        rect(0, 0, W, H, "#0b0f0d"),
        rect(0, 0, W, FLOOR, "#0e1311"),
        f'<g fill="{CREAM}" fill-opacity=".04">'
        + "".join(rect(0, y, W, 1, CREAM) for y in (12, 24, 36))
        + "</g>",
        rect(0, FLOOR, W, H - FLOOR, "#17101b"),
        '<g fill="#231829">'
        + "".join(rect(0, y, W, 1, "#231829") for y in (FLOOR, 51, 56))
        + "".join(rect(x, 47, 1, 4, "#231829") for x in (22, 76, 130, 184, 238, 292))
        + "".join(rect(x, 52, 1, 4, "#231829") for x in (48, 102, 156, 210, 264))
        + "</g>",
        rect(8, 5, 2, 2, LIME, "", blink("4s", f"{LIME};{LAV};{LIME}", "fill")),
        f'<text x="12" y="7" font-size="3.4" fill="{MUTED}" letter-spacing=".5">{caption}</text>',
    ]
    return out


def cat_sitting(ox, oy):
    """The hero cat, facing out, blinking and swishing its tail."""
    return "".join([
        f'<g fill="{FUR}">',
        rect(ox + 1, oy + 8, 10, 11, FUR), rect(ox, oy + 12, 12, 7, FUR),
        rect(ox + 2, oy + 2, 8, 7, FUR),
        rect(ox + 2, oy, 2, 2, FUR), rect(ox + 8, oy, 2, 2, FUR),
        "</g>",
        f'<g fill="{LIME}">',
        rect(ox + 3, oy + 4, 2, 2, LIME, "", blink("4s", "2;2;0;2", "height", "0;.92;.96;1")),
        rect(ox + 7, oy + 4, 2, 2, LIME, "", blink("4s", "2;2;0;2", "height", "0;.92;.96;1")),
        "</g>",
        rect(ox + 5, oy + 7, 2, 1, LAV),
        f'<g fill="{FUR}">',
        rect(ox + 12, oy + 16, 6, 2, FUR),
        rect(ox + 17, oy + 10, 2, 7, FUR, "",
             f'<animateTransform attributeName="transform" type="rotate" values="-12 {ox + 18} {oy + 17};14 {ox + 18} {oy + 17};-12 {ox + 18} {oy + 17}" dur="2.2s" repeatCount="indefinite" />'),
        "</g>",
    ])


def cat_back(ox, oy):
    """The cat from behind, watching the city through the window."""
    return "".join([
        f'<g fill="{FUR}">',
        rect(ox + 1, oy + 8, 10, 11, FUR), rect(ox, oy + 12, 12, 7, FUR),
        rect(ox + 2, oy + 2, 8, 7, FUR),
        rect(ox + 2, oy, 2, 2, FUR), rect(ox + 8, oy, 2, 2, FUR),
        "</g>",
        rect(ox + 3, oy + 1, 1, 1, LAV, 'fill-opacity=".5"'),
        rect(ox + 8, oy + 1, 1, 1, LAV, 'fill-opacity=".5"'),
        f'<g fill="{FUR}">',
        rect(ox - 6, oy + 17, 7, 2, FUR),
        rect(ox - 7, oy + 19, 2, 5, FUR, "",
             f'<animateTransform attributeName="transform" type="rotate" values="-18 {ox - 6} {oy + 19};18 {ox - 6} {oy + 19};-18 {ox - 6} {oy + 19}" dur="3s" repeatCount="indefinite" />'),
        "</g>",
    ])


def cat_sleeping(ox, oy):
    """A curled-up loaf of cat, breathing slowly, with drifting z's."""
    body = "".join([
        rect(ox + 3, oy + 1, 10, 1, FUR), rect(ox + 1, oy + 2, 14, 5, FUR), rect(ox, oy + 3, 16, 3, FUR),
        rect(ox + 11, oy, 6, 5, FUR), rect(ox + 11, oy - 2, 2, 2, FUR), rect(ox + 15, oy - 2, 2, 2, FUR),
        rect(ox + 12, oy + 2, 2, 1, LAV), rect(ox + 15, oy + 2, 1, 1, LAV),
        rect(ox + 2, oy + 6, 11, 1, "#45434f"),
    ])
    zs = "".join(
        f'<text x="{ox + 18 + i * 3}" y="{oy - 1 - i * 3}" font-size="{3 + i}" fill="{LIME}" opacity="0">z'
        f'<animate attributeName="opacity" values="0;1;0" dur="3s" begin="{i}s" repeatCount="indefinite" />'
        f'<animate attributeName="y" values="{oy - 1 - i * 3};{oy - 4 - i * 3}" dur="3s" begin="{i}s" repeatCount="indefinite" /></text>'
        for i in range(3)
    )
    breathe = f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -.4;0 0" dur="3s" repeatCount="indefinite" />'
    return f"<g>{body}{breathe}</g>{zs}"


def cat_in_box(ox, oy):
    """The cat peeking out of a cardboard box."""
    return "".join([
        f'<g fill="{FUR}">',
        rect(ox + 4, oy + 2, 8, 7, FUR), rect(ox + 4, oy, 2, 2, FUR), rect(ox + 10, oy, 2, 2, FUR),
        "</g>",
        rect(ox + 5, oy + 4, 2, 2, LIME, "", blink("5s", "2;2;0;2", "height", "0;.9;.95;1")),
        rect(ox + 9, oy + 4, 2, 2, LIME, "", blink("5s", "2;2;0;2", "height", "0;.9;.95;1")),
        rect(ox + 7, oy + 7, 2, 1, LAV),
        rect(ox, oy + 8, 16, 9, "#8a5a3c"), rect(ox, oy + 8, 16, 1, "#a06a48"),
        rect(ox - 3, oy + 6, 4, 2, "#a06a48"), rect(ox + 15, oy + 6, 4, 2, "#a06a48"),
        rect(ox + 6, oy + 11, 4, 1, "#6b452d"),
    ])


def plant(x, y):
    return "".join([
        rect(x + 1, y + 7, 5, 6, "#8a5a3c"), rect(x, y + 6, 7, 1, "#a06a48"),
        f'<g fill="{LIME}">',
        rect(x + 3, y, 1, 6, LIME), rect(x + 1, y + 1, 2, 2, LIME), rect(x + 4, y - 1, 2, 2, LIME),
        rect(x, y + 4, 2, 2, LIME), rect(x + 5, y + 3, 2, 2, LIME),
        "</g>",
    ])


def mug(x, y):
    return "".join([
        rect(x, y, 5, 6, CREAM, 'fill-opacity=".85"'), rect(x + 5, y + 1, 2, 3, CREAM, 'fill-opacity=".85"'),
        rect(x + 1, y + 1, 3, 1, WOOD), rise(x + 1, y - 3, "2.4s"), rise(x + 3, y - 4, "2.8s"),
    ])


def ceiling_lamp(x):
    return "".join([
        rect(x + 3, 0, 2, 4, "#3a403c"), rect(x, 4, 8, 2, GOLD),
        rect(x - 8, 6, 24, 3, GOLD, 'fill-opacity=".05"'),
    ])


# ---------------------------------------------------------------- rooms


def toolkit():
    out = shell("~/jkznx/toolkit · the workbench")
    # pegboard with tools
    out += [rect(26, 11, 56, 28, "#1a1f1c"), rect(27, 12, 54, 26, PANEL)]
    out.append('<g fill="#0b0d0c">' + "".join(
        rect(x, y, 1, 1, "#0b0d0c") for x in range(29, 80, 4) for y in range(14, 37, 4)) + "</g>")
    out += [
        # wrench
        rect(33, 14, 6, 3, LAV), rect(35, 14, 2, 2, PANEL), rect(35, 17, 2, 15, LAV), rect(34, 31, 4, 2, LAV),
        # screwdriver
        rect(44, 14, 3, 7, LIME), rect(45, 21, 1, 11, "#cfc9d8"),
        # pliers
        rect(52, 14, 2, 10, TEAL), rect(56, 14, 2, 10, TEAL), rect(52, 24, 6, 2, "#cfc9d8"),
        rect(53, 26, 1, 6, "#cfc9d8"), rect(56, 26, 1, 6, "#cfc9d8"),
        # hammer
        rect(63, 14, 10, 4, MUTED), rect(67, 18, 2, 15, WOOD),
        # tape roll
        rect(75, 15, 5, 5, GOLD), rect(77, 17, 1, 1, PANEL),
    ]
    # workbench
    out += [
        rect(92, 34, 118, 3, WOOD), rect(92, 37, 118, 1, WOOD_DARK),
        rect(95, 38, 3, 8, WOOD_DARK), rect(204, 38, 3, 8, WOOD_DARK),
    ]
    # ESP32 board wired to a breadboard
    out += [
        rect(98, 30, 16, 4, "#2f6b45"), rect(102, 31, 6, 2, PANEL), rect(110, 31, 2, 1, "#cfc9d8"),
        rect(99, 31, 1, 1, RED, "", blink(".8s", "1;1;0;0", key_times="0;.5;.5;1")),
        rect(114, 31, 6, 1, LAV, 'fill-opacity=".8"'), rect(114, 32, 7, 1, TEAL, 'fill-opacity=".8"'),
        rect(120, 30, 18, 4, CREAM, 'fill-opacity=".8"'),
        '<g fill="#8f8a9c">' + "".join(rect(x, 31, 1, 1, MUTED) for x in range(122, 137, 2))
        + "".join(rect(x, 33, 1, 1, MUTED) for x in range(122, 137, 2)) + "</g>",
        rect(130, 28, 2, 2, LIME, "", blink("1.4s")),
    ]
    # soldering iron in its stand, smoking
    out += [
        rect(144, 32, 6, 2, METAL), rect(146, 25, 1, 7, MUTED), rect(145, 20, 3, 6, LAV),
        rect(146, 26, 1, 1, "#ff9f5d", "", blink("1.2s", "1;.4;1")),
        rise(147, 18, "2.6s", 5), rise(145, 17, "3.2s", 6),
    ]
    # laptop
    out += [
        rect(162, 32, 30, 2, METAL), rect(165, 18, 24, 14, METAL), rect(167, 20, 20, 10, "#050806"),
        rect(169, 22, 2, 1, LAV),
        rect(172, 22, 10, 1, LIME, "", blink("5s", "2;10;10;2", "width")),
        rect(169, 25, 14, 1, CREAM, 'fill-opacity=".45"', blink("5s", "0;0;14;14;0", "width", "0;.2;.45;.9;1")),
        rect(169, 27, 2, 1, LAV),
        rect(172, 27, 2, 1, LIME, "", blink("1s", "1;1;0;0", key_times="0;.5;.5;1")),
    ]
    out.append(mug(196, 28))
    # toolbox on the floor with the cat on top
    out += [
        rect(222, 37, 26, 9, LAV), rect(222, 37, 26, 1, "#c79ae8"), rect(232, 34, 6, 1, MUTED),
        rect(231, 35, 1, 2, MUTED), rect(238, 35, 1, 2, MUTED), rect(233, 40, 4, 2, PANEL),
    ]
    out.append(cat_sitting(229, 18))
    # stacked containers
    for x, y, c in ((258, 40, TEAL), (269, 40, LAV), (280, 40, LIME), (263, 34, LIME), (274, 34, TEAL), (268, 28, LAV)):
        out += [rect(x, y, 10, 6, c, 'fill-opacity=".75"'), rect(x + 1, y + 1, 8, 1, "#0b0f0d", 'fill-opacity=".35"')]
    out.append(f'<text x="273" y="25" font-size="2.6" fill="{MUTED}" text-anchor="middle">docker compose up</text>')
    out.append(ceiling_lamp(150))
    return out


def field_log():
    out = shell("~/jkznx/field-log · the night shift")
    # wall calendar with today's cell blinking
    out += [rect(24, 10, 18, 20, CREAM, 'fill-opacity=".8"'), rect(24, 10, 18, 4, LAV)]
    out.append('<g fill="#8f8a9c">' + "".join(
        rect(x, y, 2, 2, MUTED) for x in range(26, 41, 3) for y in range(16, 28, 3)) + "</g>")
    out.append(rect(32, 22, 2, 2, LIME, "", blink("1.6s")))
    # trophy shelf
    out += [
        rect(50, 28, 26, 2, PLUM),
        rect(57, 17, 9, 5, GOLD), rect(55, 18, 2, 3, GOLD), rect(66, 18, 2, 3, GOLD),
        rect(60, 22, 3, 3, GOLD), rect(58, 25, 7, 3, WOOD),
        f'<text x="61.5" y="27.3" font-size="2.4" fill="{GOLD}" text-anchor="middle">#6</text>',
        rect(69, 20, 5, 8, TEAL, 'fill-opacity=".8"'), rect(70, 21, 3, 1, PANEL),
    ]
    # desk with SIEM monitor, runbook, mug, sleepy cat
    out += [
        rect(92, 34, 120, 3, WOOD), rect(92, 37, 120, 1, WOOD_DARK),
        rect(95, 38, 3, 8, WOOD_DARK), rect(206, 38, 3, 8, WOOD_DARK),
        rect(112, 12, 44, 20, METAL), rect(114, 14, 40, 15, "#050806"),
        rect(131, 32, 4, 2, METAL), rect(126, 33, 14, 1, METAL),
    ]
    for i, (x, h, d) in enumerate(((116, 6, "1.8s"), (120, 9, "2.3s"), (124, 4, "1.5s"), (128, 10, "2.9s"),
                                   (132, 7, "2.1s"), (136, 11, "1.7s"), (140, 5, "2.5s"))):
        c = LIME if i % 3 else TEAL
        out.append(rect(x, 27 - h, 3, h, c, 'fill-opacity=".8"',
                        f'<animate attributeName="height" values="{h};{max(2, h - 4)};{h}" dur="{d}" repeatCount="indefinite" />'
                        f'<animate attributeName="y" values="{27 - h};{27 - max(2, h - 4)};{27 - h}" dur="{d}" repeatCount="indefinite" />'))
    out += [
        rect(145, 16, 7, 2, RED, "", blink("2s", "1;1;0;0", key_times="0;.6;.6;1")),
        rect(145, 20, 7, 1, CREAM, 'fill-opacity=".4"'), rect(145, 22, 5, 1, CREAM, 'fill-opacity=".4"'),
        rect(116, 32, 9, 2, "#3a403c"),
        rect(160, 25, 10, 9, WOOD), rect(161, 26, 8, 8, CREAM, 'fill-opacity=".85"'), rect(163, 24, 4, 2, MUTED),
        rect(162, 28, 6, 1, MUTED), rect(162, 30, 5, 1, MUTED), rect(162, 32, 6, 1, LAV),
    ]
    out.append(mug(98, 28))
    out.append(cat_sleeping(180, 29))
    # wall-mounted switch with patch cables
    out += [rect(226, 10, 58, 10, "#1d2220"), rect(227, 11, 56, 8, PANEL)]
    for i, x in enumerate(range(230, 280, 4)):
        c = (LIME, TEAL, LAV)[i % 3]
        out += [rect(x, 13, 3, 3, "#0b0d0c"), rect(x, 17, 1, 1, c, "", blink(f"{0.6 + (i % 5) * 0.35:.2f}s"))]
    out.append(f'<g fill="{LAV}" fill-opacity=".55">' + "".join([
        rect(231, 16, 1, 30, LAV), rect(239, 16, 1, 26, TEAL), rect(247, 16, 1, 30, LAV),
        rect(239, 42, 12, 1, TEAL), rect(263, 16, 1, 22, LIME), rect(263, 38, 10, 1, LIME),
    ]) + "</g>")
    # router with antennas
    out += [
        rect(256, 40, 24, 6, METAL), rect(259, 34, 1, 6, MUTED), rect(276, 34, 1, 6, MUTED),
        rect(260, 42, 1, 1, LIME, "", blink(".7s")), rect(263, 42, 1, 1, LIME, "", blink("1.1s")),
        rect(266, 42, 1, 1, TEAL, "", blink("1.9s")),
    ]
    out.append(ceiling_lamp(130))
    return out


def expeditions():
    out = shell("~/jkznx/expeditions · the map room")
    # wall map with a dotted route and seven pins
    out += [rect(22, 9, 66, 32, PLUM), rect(24, 11, 62, 28, "#121a2e")]
    out.append(f'<g fill="{SKYLINE}">' + "".join([
        rect(27, 14, 14, 8, SKYLINE), rect(30, 22, 8, 6, SKYLINE), rect(46, 13, 12, 10, SKYLINE),
        rect(50, 23, 6, 10, SKYLINE), rect(62, 15, 18, 9, SKYLINE), rect(72, 26, 8, 6, SKYLINE),
    ]) + "</g>")
    pins = [(32, 18), (36, 26), (52, 17), (53, 29), (66, 19), (75, 21), (76, 29)]
    dots = []
    for (x1, y1), (x2, y2) in zip(pins, pins[1:]):
        for t in (0.25, 0.5, 0.75):
            dots.append(rect(round(x1 + (x2 - x1) * t), round(y1 + (y2 - y1) * t), 1, 1, LIME))
    out.append(f'<g fill="{LIME}" fill-opacity=".6">' + "".join(dots) + "</g>")
    for i, (x, y) in enumerate(pins):
        out.append(rect(x - 1, y - 1, 2, 2, LAV, "",
                        f'<animate attributeName="fill" values="{LAV};{LIME};{LAV}" dur="7s" begin="{i}s" repeatCount="indefinite" />'))
    # cartridge shelf: one slot per project, 01 to 07
    out += [rect(98, 10, 56, 32, "#1a1f1c"), rect(99, 11, 54, 30, PANEL), rect(99, 25, 54, 2, PLUM), rect(99, 39, 54, 2, PLUM)]
    colors = (LAV, LIME, TEAL, GOLD, LAV, LIME, TEAL)
    slots = [(102, 14), (114, 14), (126, 14), (138, 14), (102, 28), (114, 28), (126, 28)]
    for i, ((x, y), c) in enumerate(zip(slots, colors)):
        extra = ""
        if i == 0:
            extra = '<animateTransform attributeName="transform" type="translate" values="0 0;0 0;0 -2;0 -2;0 0" keyTimes="0;.6;.7;.9;1" dur="4s" repeatCount="indefinite" />'
        out.append(f"<g>{rect(x, y, 9, 11, c, 'fill-opacity=\".8\"')}{rect(x + 1, y + 2, 7, 5, '#0b0f0d', 'fill-opacity=\".55\"')}"
                   f'<text x="{x + 4.5}" y="{y + 5.9}" font-size="2.6" fill="{CREAM}" text-anchor="middle">0{i + 1}</text>{extra}</g>')
    out.append(rect(138, 28, 9, 11, "#0b0d0c"))
    # backpack and hanging lantern
    out += [
        rect(162, 33, 14, 13, LAV), rect(164, 31, 10, 2, LAV), rect(165, 38, 8, 5, "#8f5cc0"),
        rect(166, 29, 6, 2, PLUM), rect(163, 35, 1, 8, PLUM),
        rect(181, 0, 1, 12, "#3a403c"), rect(178, 12, 7, 2, METAL), rect(179, 14, 5, 6, GOLD, "", blink("3s", "1;.7;1;.85;1")),
        rect(178, 20, 7, 1, METAL),     ]
    out.append(cat_in_box(196, 29))
    # door out, with light leaking underneath
    out += [
        rect(236, 8, 26, 38, WOOD_DARK), rect(238, 10, 22, 36, PLUM_DARK),
        rect(240, 12, 18, 14, PLUM, 'fill-opacity=".6"'), rect(240, 29, 18, 14, PLUM, 'fill-opacity=".6"'),
        rect(256, 28, 2, 2, GOLD),
        rect(238, 45, 22, 1, GOLD, 'fill-opacity=".5"', blink("4s", ".5;.9;.5")),
        rect(240, 3, 18, 4, PANEL), f'<text x="249" y="6" font-size="2.6" fill="{LIME}" text-anchor="middle">next ↗</text>',
    ]
    out.append(plant(272, 33))
    return out


def city_window():
    out = shell("~/jkznx/contribution-city · the view")
    # big window over the skyline
    out += [rect(36, 10, 228, 28, LAV, 'fill-opacity=".55"'), rect(38, 12, 224, 24, NIGHT)]
    out.append(f'<g fill="{CREAM}">' + "".join(
        rect(x, y, 1, 1, CREAM, "", blink(f"{d}s", f"{a};1;{a}"))
        for x, y, d, a in ((48, 14, 2.2, .1), (71, 17, 3.1, .2), (96, 13, 2.7, .2), (122, 16, 1.9, .3),
                           (183, 14, 3.6, .3), (214, 17, 2.4, .1), (240, 13, 2.9, .2), (255, 15, 3.3, .2))) + "</g>")
    out += [rect(140, 14, 5, 5, "#f1edd9"), rect(142, 14, 3, 3, NIGHT, 'fill-opacity=".9"')]
    # skyline: towers of different heights, tops tinted like the contribution city
    towers = [(40, 14, 8), (49, 20, 6), (56, 10, 7), (64, 17, 9), (74, 12, 6), (81, 22, 8), (90, 15, 7),
              (98, 9, 6), (105, 18, 9), (115, 13, 7), (123, 21, 6), (130, 11, 8), (159, 16, 7), (167, 23, 9),
              (177, 12, 6), (184, 19, 8), (193, 14, 7), (201, 24, 6), (208, 10, 9), (218, 17, 7), (226, 13, 6),
              (233, 20, 8), (242, 11, 7), (250, 16, 11)]
    win = []
    for i, (x, h, w) in enumerate(towers):
        h = max(5, h - 6)
        top = 36 - h
        tint = (LIME, LAV, TEAL)[i % 3]
        out += [rect(x, top, w, h, SKYLINE), rect(x, top, w, 1, tint, 'fill-opacity=".7"')]
        for j, wy in enumerate(range(top + 3, 34, 3)):
            if (i + j) % 3 == 0:
                d = 1.6 + ((i * 7 + j * 3) % 9) * 0.4
                win.append(rect(x + 2, wy, 1, 1, GOLD, "", blink(f"{d:.1f}s", "1;1;.15;1", key_times="0;.7;.8;1")))
            if (i + j) % 4 == 1 and w > 6:
                win.append(rect(x + w - 3, wy, 1, 1, GOLD, 'opacity=".7"'))
    out.append(f'<g fill="{GOLD}">' + "".join(win) + "</g>")
    out += [
        rect(149, 12, 2, 24, LAV, 'fill-opacity=".55"'), rect(38, 22, 224, 1, LAV, 'fill-opacity=".35"'),
        rect(32, 38, 236, 2, PLUM), rect(34, 40, 232, 1, PLUM_DARK),
    ]
    out.append(cat_back(118, 19))
    # telescope on a tripod and a radiator
    out += [
        rect(276, 22, 12, 3, MUTED), rect(274, 22, 2, 3, LAV), rect(288, 21, 3, 5, MUTED),
        rect(281, 25, 1, 21, METAL), rect(277, 34, 1, 12, METAL), rect(285, 34, 1, 12, METAL),
        rect(10, 30, 18, 16, PLUM_DARK),
        '<g fill="#3a2c45">' + "".join(rect(x, 31, 2, 14, PLUM) for x in range(11, 28, 4)) + "</g>",
    ]
    out.append(plant(18, 17))
    return out


def base_camp():
    out = shell("~/jkznx/base-camp · come say hi")
    # couch with the cat asleep on it
    out += [
        rect(22, 26, 64, 12, PLUM), rect(18, 30, 6, 16, PLUM_DARK), rect(84, 30, 6, 16, PLUM_DARK),
        rect(24, 36, 60, 6, "#4a3858"), rect(24, 42, 60, 2, PLUM_DARK),
        rect(26, 44, 2, 2, WOOD_DARK), rect(80, 44, 2, 2, WOOD_DARK),
        rect(27, 29, 10, 7, LIME, 'fill-opacity=".8"'), rect(28, 30, 8, 1, "#0b0f0d", 'fill-opacity=".2"'),
    ]
    out.append(cat_sleeping(48, 29))
    # floor lamp
    out += [
        rect(99, 12, 12, 6, GOLD, "", blink("5s", "1;.85;1")), rect(104, 18, 1, 26, "#3a403c"), rect(100, 44, 9, 2, "#3a403c"),
    ]
    # neon sign
    out.append(
        f'<text x="160" y="22" font-size="9" font-weight="700" fill="{LIME}" text-anchor="middle" letter-spacing="1">say hi'
        '<animate attributeName="fill-opacity" values="1;1;.3;1;1;.5;1" keyTimes="0;.6;.62;.64;.8;.82;1" dur="5s" repeatCount="indefinite" /></text>'
    )
    out.append(rect(130, 25, 60, 1, LIME, 'fill-opacity=".15"'))
    # side table with a phone, and a mailbox with a letter popping up
    out += [
        rect(126, 36, 18, 2, WOOD), rect(128, 38, 2, 8, WOOD_DARK), rect(140, 38, 2, 8, WOOD_DARK),
        rect(129, 32, 12, 4, LAV), rect(128, 31, 4, 2, "#8f5cc0"), rect(138, 31, 4, 2, "#8f5cc0"),
        rect(133, 33, 4, 2, PLUM),
        rect(176, 34, 1, 12, METAL), rect(170, 28, 14, 7, LAV), rect(170, 27, 14, 1, "#c79ae8"),
        rect(184, 29, 1, 6, LIME, "",
             '<animateTransform attributeName="transform" type="rotate" values="0 184 35;0 184 35;-90 184 35;-90 184 35;0 184 35" keyTimes="0;.3;.4;.85;1" dur="4s" repeatCount="indefinite" />'),
        f'<g>{rect(172, 25, 9, 6, CREAM)}{rect(173, 26, 7, 1, MUTED)}{rect(176, 27, 1, 1, RED)}'
        '<animateTransform attributeName="transform" type="translate" values="0 4;0 4;0 0;0 0;0 4" keyTimes="0;.3;.45;.85;1" dur="4s" repeatCount="indefinite" /></g>',
        rect(170, 30, 14, 5, LAV),
    ]
    # front door, slightly open, with a welcome mat
    out += [
        rect(222, 8, 26, 38, WOOD_DARK), rect(224, 10, 22, 36, GOLD, 'fill-opacity=".25"', blink("6s", ".2;.35;.2", "fill-opacity")),
        rect(224, 10, 16, 36, PLUM_DARK), rect(226, 12, 12, 14, PLUM, 'fill-opacity=".6"'), rect(226, 29, 12, 14, PLUM, 'fill-opacity=".6"'),
        rect(236, 28, 2, 2, GOLD),
        rect(218, 47, 34, 4, "#4a3858"), f'<text x="235" y="50.2" font-size="2.6" fill="{LIME}" text-anchor="middle">welcome</text>',
        rect(254, 16, 4, 1, MUTED), rect(254, 17, 1, 3, MUTED), rect(252, 20, 8, 10, TEAL, 'fill-opacity=".7"'),
    ]
    out.append(plant(272, 33))
    out.append(ceiling_lamp(158))
    return out


ROOMS = {
    "room-toolkit.svg": (toolkit, "Toolkit room",
                         "A pixel-art workbench at night: a pegboard of tools, an ESP32 board wired to a breadboard, a smoking soldering iron, a laptop, stacked containers and the cat sitting on a toolbox."),
    "room-field-log.svg": (field_log, "Field log room",
                           "A pixel-art night-shift desk: a wall calendar, a #6 trophy, a monitor of live SIEM bars with a blinking alert, a runbook, a sleeping cat and a wall-mounted network switch with patch cables."),
    "room-expeditions.svg": (expeditions, "Expeditions room",
                             "A pixel-art map room: a wall map with a dotted route through seven pins, a shelf of seven project cartridges, a backpack, a lantern, the cat peeking out of a box and a door marked next."),
    "room-contribution-city.svg": (city_window, "Contribution city window",
                                   "A pixel-art window looking out over a night skyline with flickering lit windows, the cat watching from the sill and a telescope beside it."),
    "room-base-camp.svg": (base_camp, "Base camp room",
                           "A pixel-art living room: a couch with the cat asleep on it, a floor lamp, a flickering neon sign that says say hi, a phone, a mailbox with a letter popping out and a half-open front door."),
}


def render(builder, title, desc):
    body = "\n  ".join(builder())
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="240" viewBox="0 0 {W} {H}" '
        'shape-rendering="crispEdges" role="img" aria-labelledby="title desc">\n'
        f'  <title id="title">{title}</title>\n  <desc id="desc">{desc}</desc>\n'
        "  <style>text { font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; }</style>\n"
        f"  {body}\n</svg>\n"
    )


def main():
    assets = Path(__file__).resolve().parent.parent / "assets"
    for name, (builder, title, desc) in ROOMS.items():
        (assets / name).write_text(render(builder, title, desc), encoding="utf-8")
        print("wrote", assets / name)


if __name__ == "__main__":
    main()
