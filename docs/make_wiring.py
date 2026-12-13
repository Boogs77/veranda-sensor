"""Draws the assembly diagram: writes wiring.svg next to this file."""

from pathlib import Path

W, H = 1123, 794  # A4 landscape at 96 dpi
BLUE = "#1414d8"
out = []


def rect(x, y, w, h, fill="none", stroke="none", sw=1, rx=0, extra=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" '
               f'stroke="{stroke}" stroke-width="{sw}" {extra}/>')


def circle(x, y, r, fill, stroke="none", sw=1):
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def line(x1, y1, x2, y2, color, sw=1, extra=""):
    out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{sw}" {extra}/>')


def text(x, y, s, size=12, color="#000", anchor="start", bold=True, extra=""):
    weight = "bold" if bold else "normal"
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" text-anchor="{anchor}" '
               f'font-weight="{weight}" {extra}>{s}</text>')


def label(x, y, s, size=12, anchor="start"):
    text(x, y, s, size, "#000", anchor)


def wire(points, color, sw=4):
    d = " ".join(f"{x},{y}" for x, y in points)
    out.append(f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linejoin="round"/>')
    for x, y in (points[0], points[-1]):
        circle(x, y, 5, color)


def frame():
    rect(0, 0, W, H, "#fff")
    rect(14, 14, W - 28, H - 28, stroke="#8b1a1a")
    rect(28, 28, W - 56, H - 56, stroke="#8b1a1a")
    step = (W - 56) / 5
    for i in range(5):
        for y in (25, H - 17):
            text(28 + step * i + step / 2, y, i + 1, 9, "#8b1a1a", "middle", False)
        for y1, y2 in ((14, 28), (H - 28, H - 14)):
            line(28 + step * (i + 1), y1, 28 + step * (i + 1), y2, "#8b1a1a")
    step = (H - 56) / 4
    for i, letter in enumerate("ABCD"):
        for x in (21, W - 21):
            text(x, 28 + step * i + step / 2, letter, 9, "#8b1a1a", "middle", False)
        if i < 3:
            for x1, x2 in ((14, 28), (W - 28, W - 14)):
                line(x1, 28 + step * (i + 1), x2, 28 + step * (i + 1), "#8b1a1a")


def title():
    text(W / 2, 112, "VERANDA SENSOR", 52, anchor="middle")


ROW = [255 + i * 23 for i in range(15)]
LEFT = ["A0", "G", "VU", "S3", "S2", "S1", "SC", "S0", "SK", "GND", "3V3", "EN", "RST", "GND", "VIN"]
RIGHT = ["D0", "D1", "D2", "D3", "D4", "3V3", "GND", "D5", "D6", "D7", "D8", "RX", "TX", "GND", "3V3"]


def nodemcu():
    rect(440, 195, 220, 448, "#1c1c22", "#000", 2, 6)
    # ESP-12E module with its antenna
    rect(500, 202, 100, 130, "#14213d", "#444")
    out.append('<path d="M510 226 V210 H524 V226 H538 V210 H552 V226 H566 V210 H580 V226 H590" '
               'fill="none" stroke="#c9a227" stroke-width="3"/>')
    rect(512, 236, 76, 88, "#c3c7cc", "#777", 1, 3)
    text(550, 278, "ESP-12E", 12, anchor="middle")
    text(550, 294, "ESP8266", 10, anchor="middle", bold=False)
    # USB connector and buttons
    rect(525, 612, 50, 34, "#c9ccd1", "#666", 1, 3)
    for x, name in ((458, "RST"), (618, "FLASH")):
        rect(x, 596, 24, 24, "#ddd", "#555", 1, 2)
        circle(x + 12, 608, 7, "#222")
        text(x + 12, 632, name, 7, "#fff", "middle")
    for y, left, right in zip(ROW, LEFT, RIGHT):
        circle(455, y, 6, "#d4af37")
        circle(645, y, 6, "#d4af37")
        text(466, y + 4, left, 10, "#fff")
        text(634, y + 4, right, 10, "#fff", "end")
    text(550, 180, "NodeMCU V3 LoLin (ESP8266)", 13, anchor="middle")


RC = {"SDA": 250, "SCK": 276, "MOSI": 302, "MISO": 328, "IRQ": 354, "GND": 380, "RST": 406, "3.3V": 432}


def header(x, y_top, height):
    """Black plastic strip holding the pins of a module."""
    rect(x, y_top, 16, height, "#1a1a1a", "#000", 1, 2)


def dht():
    # black carrier board with its three pins
    rect(846, 228, 62, 124, "#20242b", "#000", 2, 4)
    header(836, 240, 100)
    for name, y in (("VCC", 255), ("DATA", 290), ("GND", 325)):
        line(830, y, 846, y, "#c9ccd1", 6)
        circle(830, y, 6, "#d4af37")
        text(857, y + 4, name, 10, "#fff")
    rect(890, 254, 14, 30, "#1a1a1a", "#777", 1, 2)
    text(897, 272, "103", 7, "#fff", "middle", False, 'transform="rotate(-90 897 269)"')
    # white shell of the sensor: body with rows of slots, mounting tab on the right
    rect(1010, 262, 46, 58, "#eef0f2", "#9aa0a8", 2, 10)
    circle(1036, 291, 10, "#fff", "#9aa0a8", 2)
    rect(908, 218, 108, 146, "url(#shell)", "#9aa0a8", 2, 9)
    for col in range(4):
        for row in range(6):
            rect(919 + col * 23, 229 + row * 21, 16, 13, "#59606b", "#c9ccd1", 1, 4)
    text(962, 381, "AM2302", 11, anchor="middle")
    text(940, 202, "DHT22 temperature / humidity", 12, anchor="middle")


def pir():
    # board with two mounting holes and the pin header on the left
    rect(838, 418, 232, 164, "#1f7a3d", "#0e4a22", 2, 6)
    header(846, 444, 112)
    for name, y in (("VCC", 460), ("OUT", 500), ("GND", 540)):
        circle(854, y, 6, "#d4af37")
        text(868, y + 4, name, 10, "#fff")
    for y in (433, 567):
        circle(912, y, 7, "#fff", "#c9a227", 3)
    # square white base and faceted dome lens
    rect(918, 431, 140, 140, "#f3f4f6", "#b8bcc4", 2, 8)
    circle(988, 501, 62, "url(#dome)", "#aab0b9", 2)
    out.append('<clipPath id="lens"><circle cx="988" cy="501" r="61"/></clipPath><g clip-path="url(#lens)">')
    r = 13
    for col in range(-4, 5):
        for row in range(-4, 5):
            cx = 988 + col * r * 1.5
            cy = 501 + (row + (col % 2) / 2) * r * 1.732
            points = " ".join(f"{cx + dx:.1f},{cy + dy:.1f}" for dx, dy in
                              ((r, 0), (r / 2, r * .866), (-r / 2, r * .866), (-r, 0), (-r / 2, -r * .866), (r / 2, -r * .866)))
            out.append(f'<polygon points="{points}" fill="none" stroke="#c3c8d0" stroke-width="1.4"/>')
    out.append('</g>')
    out.append('<ellipse cx="966" cy="476" rx="18" ry="11" fill="#fff" opacity=".8" transform="rotate(-35 966 476)"/>')
    text(954, 601, "HC-SR501 motion sensor", 12, anchor="middle")


def gradients():
    out.append('<defs><radialGradient id="dome" cx="40%" cy="35%" r="70%">'
               '<stop offset="0" stop-color="#ffffff"/><stop offset="0.7" stop-color="#eceef2"/>'
               '<stop offset="1" stop-color="#c2c7cf"/></radialGradient>'
               '<linearGradient id="shell" x1="0" x2="1"><stop offset="0" stop-color="#ffffff"/>'
               '<stop offset="1" stop-color="#e3e6ea"/></linearGradient></defs>')


def table():
    label(62, 214, "CONNECTIONS", 13)
    rows = [("NodeMCU", "Goes to"), ("D2", "DHT22 DATA"), ("3V3", "DHT22 VCC"), ("D4", "HC-SR501 OUT"),
            ("VIN", "+5V, HC-SR501 VCC"), ("GND", "DHT22, PIR, supply GND")]
    for i, (a, b) in enumerate(rows):
        y = 224 + i * 21
        rect(62, y, 70, 21, "#eee" if i == 0 else "#fff", "#555")
        rect(132, y, 170, 21, "#eee" if i == 0 else "#fff", "#555")
        text(97, y + 15, a, 11, anchor="middle")
        text(140, y + 15, b, 11, bold=i == 0)


def wiring():
    # DHT22
    wire([(645, ROW[5]), (760, ROW[5]), (760, 255), (830, 255)], "#ff4fd8")
    wire([(645, ROW[2]), (735, ROW[2]), (735, 290), (830, 290)], "#00b31a")
    wire([(645, ROW[6]), (785, ROW[6]), (785, 325), (830, 325)], "#000")
    # PIR
    wire([(645, ROW[4]), (700, ROW[4]), (700, 500), (852, 500)], "#1565ff")
    wire([(645, ROW[13]), (680, ROW[13]), (680, 540), (852, 540)], "#000")
    wire([(455, ROW[14]), (420, ROW[14]), (420, 672), (720, 672), (720, 460), (852, 460)], "#e00000")
    circle(420, ROW[14], 5, "#e00000")
    # supply
    wire([(338, 568), (380, 568), (380, ROW[14]), (455, ROW[14])], "#e00000")
    wire([(338, 542), (400, 542), (400, ROW[13]), (455, ROW[13])], "#000")
    text(400, ROW[14] + 18, "+5V", 12, anchor="end")
    text(410, ROW[13] - 8, "GND", 12)
    text(560, 690, "+5V to the motion sensor", 11)


def power():
    # AC-DC module
    rect(215, 505, 135, 110, "#1f7a3d", "#0e4a22", 2, 4)
    rect(262, 522, 52, 58, "#e0b21f", "#8a6d0b", 2, 3)
    rect(236, 588, 46, 18, "#2456c8", "#12306e", 1, 2)
    circle(327, 596, 13, "#222", "#999", 2)
    circle(326, 522, 10, "#222", "#999", 2)
    for y, name in ((530, "AC"), (590, "AC")):
        circle(227, y, 6, "#d4af37")
        text(237, y + 4, name, 10, "#fff")
    for y, name in ((542, "GND"), (568, "+5V")):
        circle(338, y, 6, "#d4af37")
        text(330, y + 4, name, 10, "#fff", "end")
    label(282, 490, "ISOLATED 5 V 0.7 A SUPPLY", 11, "middle")
    # mains terminal
    rect(62, 510, 44, 100, "#2f9e44", "#14532d", 2, 3)
    for y, name in ((530, "L"), (590, "N")):
        circle(84, y, 10, "#c9ccd1", "#555", 2)
        line(78, y - 5, 90, y + 5, "#555", 2)
        text(52, y + 5, name, 16, anchor="middle")
    label(108, 490, "MAINS 230 V AC", 12, "middle")
    wire([(84, 590), (227, 590)], "#1f4fd1", 5)
    wire([(84, 530), (227, 530)], "#7a4419", 5)
    # suggested fuse, not fitted on the original
    rect(128, 518, 62, 24, "#fff", "#d00000", 2, 4, 'stroke-dasharray="5 3"')
    line(135, 530, 183, 530, "#7a4419", 2)
    label(159, 628, "Suggested fuse T500mA", 10, "middle")
    text(159, 642, "not fitted on the original", 9, "#d00000", "middle")
    # warning
    rect(52, 678, 250, 62, "#fff4cc", "#d00000", 2, 6)
    out.append('<path d="M82 688 L104 728 H60 Z" fill="#ffd400" stroke="#000" stroke-width="2"/>')
    text(82, 723, "!", 24, anchor="middle")
    text(114, 708, "DANGER: 230 V", 13, "#d00000")
    text(114, 726, "Unplug before touching", 10)


def title_block():
    x, y = 780, 708
    rect(x, y, 315, 58, stroke="#8b1a1a")
    line(x, y + 24, x + 315, y + 24, "#8b1a1a")
    line(x, y + 41, x + 315, y + 41, "#8b1a1a")
    line(x + 250, y, x + 250, y + 58, "#8b1a1a")
    text(x + 8, y + 16, "TITLE:", 9, "#8b1a1a", bold=False)
    text(x + 145, y + 17, "VERANDA SENSOR", 13, anchor="middle")
    text(x + 258, y + 16, "REV: 1.0", 10, BLUE, bold=False)
    text(x + 8, y + 36, "Project: github.com/Boogs77", 10, bold=False)
    text(x + 258, y + 36, "Sheet: 1/1", 10, bold=False)
    text(x + 8, y + 53, "Date: 2026-12-13", 10, bold=False)
    text(x + 120, y + 53, "Drawn by: Boogs77", 10, bold=False)


gradients()
frame()
title()
table()
nodemcu()
dht()
pir()
power()
wiring()
title_block()

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
       f'font-family="Verdana, DejaVu Sans, sans-serif">\n' + "\n".join(out) + "\n</svg>\n")
Path(__file__).with_name("wiring.svg").write_text(svg, encoding="utf-8")
