#!/usr/bin/env python3
"""Draw the boot splash emblem and spinner. Usage: make-splash.py WALLPAPER.png OUTDIR"""
import math
import sys
from pathlib import Path

import cairo

wallpaper, out = sys.argv[1], Path(sys.argv[2])


def canvas(size):
    surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, size, size)
    return surface, cairo.Context(surface)


# Emblem: the wallpaper hills in a rounded square
size, r = 132, 32
surface, c = canvas(size)
for x, y, a in ((size - r, r, -90), (size - r, size - r, 0), (r, size - r, 90), (r, r, 180)):
    c.arc(x, y, r - 1, math.radians(a), math.radians(a + 90))
c.close_path()
c.save()
c.clip_preserve()
image = cairo.ImageSurface.create_from_png(wallpaper)
scale = size / (image.get_height() * .85)
c.scale(scale, scale)
c.set_source_surface(image, -image.get_width() * .44, -image.get_height() * .15)
c.get_source().set_filter(cairo.FILTER_BEST)
c.paint()
c.restore()
c.set_source_rgba(1, 1, 1, .35)
c.set_line_width(1.5)
c.stroke()
surface.write_to_png(str(out / "watermark.png"))

# Spinner: a rotating arc that fades towards its tail
frames, size = 30, 40
for n in range(frames):
    surface, c = canvas(size)
    c.set_line_width(3)
    c.set_source_rgba(1, 1, 1, .15)
    c.arc(size / 2, size / 2, 16, 0, math.tau)
    c.stroke()
    head, steps = math.tau * n / frames, 40
    for i in range(steps):
        a = head - math.radians(110) * i / steps
        c.set_source_rgba(1, 1, 1, .95 * (1 - i / steps))
        c.arc(size / 2, size / 2, 16, a - math.radians(3), a)
        c.stroke()
    surface.write_to_png(str(out / f"throbber-{n + 1:04d}.png"))
