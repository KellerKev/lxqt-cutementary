#!/usr/bin/env python3
"""Draw the Cutementary wallpaper. Usage: make-wallpaper.py OUT.png [WIDTH HEIGHT]"""
import math
import sys

import cairo

out = sys.argv[1]
w, h = (int(a) for a in sys.argv[2:4]) if len(sys.argv) > 3 else (1920, 1080)
surface = cairo.ImageSurface(cairo.FORMAT_RGB24, w, h)
c = cairo.Context(surface)


def rgb(s):
    return [int(s[i:i + 2], 16) / 255 for i in (0, 2, 4)]


def fill(top, bottom, y0, y1):
    g = cairo.LinearGradient(0, y0, 0, y1)
    g.add_color_stop_rgb(0, *rgb(top))
    g.add_color_stop_rgb(1, *rgb(bottom))
    c.set_source(g)
    c.fill()


c.rectangle(0, 0, w, h)
fill("5b7fc4", "f7c9b6", 0, h * 0.75)

sun = cairo.RadialGradient(w * .68, h * .42, 0, w * .68, h * .42, h * .5)
sun.add_color_stop_rgba(0, 1, .95, .85, .75)
sun.add_color_stop_rgba(.12, 1, .92, .8, .45)
sun.add_color_stop_rgba(1, 1, .85, .75, 0)
c.set_source(sun)
c.paint()

layers = [
    (.56, .050, 1.3, 0.4, "b9a3c9", "d9b3c0"),
    (.64, .060, 1.8, 2.1, "8c8dc2", "a99ac4"),
    (.73, .055, 1.5, 4.0, "5f74b0", "7a80b8"),
    (.82, .050, 2.1, 1.2, "3d5a98", "4d66a3"),
    (.91, .040, 1.7, 3.3, "24407a", "1b3060"),
]
for base, amp, freq, phase, top, bottom in layers:
    c.move_to(0, h)
    for x in range(0, w + 8, 8):
        t = x / w * math.tau
        y = base + amp * (.7 * math.sin(freq * t + phase) + .3 * math.sin(2.7 * freq * t + 2 * phase))
        c.line_to(x, h * y)
    c.line_to(w, h)
    c.close_path()
    fill(top, bottom, h * (base - amp), h)

surface.write_to_png(out)
