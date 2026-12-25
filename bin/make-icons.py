#!/usr/bin/env python3
"""Draw the Cutelicious icon theme. Usage: make-icons.py OUTDIR

App icons are coloured tiles with a white symbol; the hills at the bottom are
taken from the wallpaper. Every shape is original and named after a function.
Icons that are not drawn here come from Papirus or from the app itself.
"""
import sys
from pathlib import Path

out = Path(sys.argv[1])

COLOURS = {
    "blue": ("#6aa5ee", "#2f66c0"), "navy": ("#4a6299", "#1b2c58"),
    "violet": ("#a391e0", "#6549ae"), "rose": ("#ee9db4", "#c2527c"),
    "peach": ("#f8b98c", "#dd7550"), "amber": ("#f6cd74", "#d4922f"),
    "green": ("#7fcfa2", "#2f8f68"), "teal": ("#6cc9cf", "#26818f"),
    "slate": ("#93a1b8", "#55637e"), "red": ("#f08e86", "#c2434a"),
}


def line(d, w=3.4, extra=""):
    return (f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" {extra}/>')


def solid(d, extra=""):
    return f'<path d="{d}" fill="#fff" {extra}/>'


def box(x, y, w, h, r, extra='fill="#fff"'):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" {extra}/>'


def dot(x, y, r, extra='fill="#fff"'):
    return f'<circle cx="{x}" cy="{y}" r="{r}" {extra}/>'


def ring(x, y, r, w=3.4):
    return dot(x, y, r, f'fill="none" stroke="#fff" stroke-width="{w}"')


SOFT = 'fill="#fff" fill-opacity=".5"'
PAGE = box(20, 15, 24, 32, 4)


def on_page(shape, colour):
    """Put a shape on the white page in the tile's dark colour."""
    return PAGE + shape.replace("#fff", COLOURS[colour][1])


# symbol: (tile colour, drawing, icon names)
APPS = {
    "files": ("blue", box(17, 17, 30, 13, 4) + box(17, 33, 30, 13, 4)
              + box(27, 22, 10, 3.4, 1.7, 'fill="#2f66c0"') + box(27, 38, 10, 3.4, 1.7, 'fill="#2f66c0"'),
              "pcmanfm-qt system-file-manager file-manager"),
    "terminal": ("navy", line("M19 23l9 8-9 8") + line("M33 41h12"),
                 "utilities-terminal qterminal terminal mini.xterm xterm"),
    "editor": ("peach", line("M18 20h20M18 28h12M18 36h7") + solid("M43 23l5 5-14 14-7 2 2-7z"),
               "featherpad accessories-text-editor text-editor noblenote"),
    "writer": ("blue", on_page(line("M25 23h14M25 30h14M25 37h8", 3), "blue"),
               "libreoffice-writer x-office-document"),
    "calc": ("green", on_page(line("M25 23h14v16H25zM25 31h14M32 23v16", 2.6), "green"),
             "libreoffice-calc x-office-spreadsheet"),
    "impress": ("peach", box(16, 17, 32, 22, 4) + line("M32 39v7M26 47h12")
                + line("M23 32l6-6 5 4 7-7", 3).replace("#fff", "#dd7550"),
                "libreoffice-impress x-office-presentation"),
    "draw": ("amber", box(17, 27, 18, 18, 4) + dot(39, 25, 9.5, SOFT), "libreoffice-draw x-office-drawing"),
    "math": ("violet", line("M17 32h5l5 12 7-26h13") + line("M37 30l8 9M45 30l-8 9", 3), "libreoffice-math"),
    "office": ("slate", box(17, 17, 13, 13, 4) + box(34, 17, 13, 13, 4, SOFT)
               + box(17, 34, 13, 13, 4, SOFT) + box(34, 34, 13, 13, 4), "libreoffice-startcenter"),
    "software": ("violet", solid("M18 27h28l-2.2 17a4 4 0 0 1-4 3.500H24.200a4 4 0 0 1-4-3.500z")
                 + line("M25 26v-3a7 7 0 0 1 14 0v3")
                 + line("M32 31v9M28 36.500l4 4 4-4", 3).replace("#fff", "#6549ae"),
                 "plasmadiscover system-software-install applications-other"),
    "update": ("teal", line("M45 30a13.500 13.500 0 0 0-24.500-5M19 34a13.500 13.500 0 0 0 24.500 5")
               + line("M20 17v8.500h8.500M44 47v-8.500h-8.500"), "system-software-update lubuntu-update"),
    "settings": ("slate", line("M17 22h30M17 32h30M17 42h30", 3, 'stroke-opacity=".55"')
                 + dot(38, 22, 4.6) + dot(25, 32, 4.6) + dot(35, 42, 4.6),
                 "preferences-system preferences-desktop lxqt-config obconf-qt kvantum"),
    "display": ("blue", box(15, 18, 34, 22, 4) + line("M32 41v5M25 47h14"),
                "preferences-desktop-display video-display"),
    "brightness": ("amber", dot(32, 31, 7) + line("M32 16v3M32 43v3M17 31h3M44 31h3M21.400 20.400l2.100 2.100M40.500 39.500"
                   "l2.100 2.100M42.600 20.400l-2.100 2.100M23.500 39.500l-2.100 2.100"), "brightnesssettings"),
    "looks": ("rose", dot(26, 26, 9.5) + dot(38, 26, 9.5, SOFT) + dot(32, 37, 9.5, SOFT),
              "preferences-desktop-theme"),
    "keyboard": ("slate", box(14, 21, 36, 22, 5) + "".join(
        dot(x, y, 1.9, 'fill="#55637e"') for y in (28, 33) for x in (21, 26.5, 32, 37.5, 43))
        + box(25, 37, 14, 2.6, 1.3, 'fill="#55637e"'), "preferences-desktop-keyboard"),
    "mouse": ("teal", box(22, 15, 20, 32, 10) + line("M32 21v6", 3).replace("#fff", "#26818f"),
              "preferences-desktop-peripherals"),
    "language": ("green", ring(32, 31, 14.5, 3) + line("M18 31h28M32 17c-9 8-9 20 0 28M32 17c9 8 9 20 0 28", 2.6),
                 "preferences-desktop-locale"),
    "bell": ("amber", solid("M32 16a10.500 10.500 0 0 1 10.500 10.500V34l3.500 5.500H18l3.500-5.500v-7.500A10.500 10.500 0 0 1 32 16z")
             + line("M28.500 44.500h7"), "preferences-desktop-notification"),
    "filetypes": ("violet", box(16, 20, 19, 26, 4, SOFT) + box(27, 16, 20, 27, 4)
                  + line("M32 24h10M32 30h10M32 36h5", 2.6).replace("#fff", "#6549ae"),
                  "preferences-desktop-filetype-association"),
    "network": ("teal", line("M32 23v8M20 39v-8h24v8") + dot(32, 20, 5) + dot(20, 41, 5) + dot(44, 41, 5),
                "preferences-system-network"),
    "power": ("green", box(14, 22, 32, 19, 5, 'fill="none" stroke="#fff" stroke-width="3.2"')
              + box(18.5, 26.5, 15, 10, 2) + box(48, 28, 3.6, 7, 1.8), "preferences-system-power-management"),
    "session": ("navy", solid("M24 19.500a2.500 2.500 0 0 1 3.800-2.100l17 11a2.500 2.500 0 0 1 0 4.200l-17 11a2.500 2.500 0 0 1-3.800-2.100z"),
                "preferences-system-session-services"),
    "clock": ("peach", ring(32, 31, 14.5) + line("M32 23v8.500l6 3.500"), "preferences-system-time"),
    "users": ("blue", dot(27, 25, 6.5) + solid("M15 44c0-7 5-11 12-11s12 4 12 11z") + dot(41, 26, 5, SOFT)
              + box(41, 35, 9, 9, 4.5, SOFT), "system-users"),
    "printer": ("slate", box(22, 15, 20, 9, 2) + box(15, 25, 34, 15, 4) + box(22, 35, 20, 12, 2)
                + line("M26 39.500h12M26 43h7", 2.2).replace("#fff", "#55637e"), "printer system-config-printer"),
    "scanner": ("teal", line("M19 21l28 9", 3.6) + box(15, 34, 34, 11, 4)
                + box(20, 38, 17, 3, 1.5, 'fill="#26818f"'), "org.kde.skanlite skanpage scanner"),
    "volume": ("rose", line("M21 18v26M32 18v26M43 18v26", 3, 'stroke-opacity=".55"')
               + dot(21, 36, 4.6) + dot(32, 24, 4.6) + dot(43, 32, 4.6), "multimedia-volume-control"),
    "pictures": ("teal", box(15, 18, 34, 27, 5) + dot(24, 26, 3.4, 'fill="#f6cd74"')
                 + '<path d="M19 41l8-8 5 4 7-9 7 9v4z" fill="#26818f"/>', "lximage-qt image-viewer"),
    "screenshot": ("rose", line("M17 25v-5a3 3 0 0 1 3-3h5M39 17h5a3 3 0 0 1 3 3v5M47 37v5a3 3 0 0 1-3 3h-5"
                                "M25 45h-5a3 3 0 0 1-3-3v-5") + dot(32, 31, 6), "screengrab applets-screenshooter"),
    "archive": ("amber", box(15, 17, 34, 10, 3) + solid("M18 30h28v12a4 4 0 0 1-4 4H22a4 4 0 0 1-4-4z")
                + box(27, 34, 10, 3.6, 1.8, 'fill="#d4922f"'), "lxqt-archiver utilities-file-archiver"),
    "reader": ("red", solid("M31 21c-4-3-9-3.500-14-3v24c5-.5 10 0 14 3z")
               + solid("M33 21c4-3 9-3.500 14-3v24c-5-.5-10 0-14 3z", 'fill-opacity=".72"'), "qpdfview document-viewer"),
    "calculator": ("navy", box(19, 15, 26, 8, 3) + "".join(
        box(x, y, 6.4, 6.4, 2, 'fill="#fff"' if x < 38 else 'fill="#f8b98c"')
        for y in (27, 36.5) for x in (19, 28.8, 38.6)), "qalculate-qt accessories-calculator"),
    "clipboard": ("violet", box(19, 18, 26, 29, 4) + box(26, 14, 12, 7, 3, 'fill="#fff" stroke="#6549ae" stroke-width="2"')
                  + line("M25 28h14M25 34h14M25 40h8", 2.6).replace("#fff", "#6549ae"), "qlipper"),
    "monitor": ("green", line("M15 32h7l4-11 7 21 5-14 2.500 4H49"), "qps utilities-system-monitor"),
    "disk": ("slate", dot(32, 31, 16) + solid("M32 31V15a16 16 0 0 1 16 16z").replace("#fff", "#f8b98c")
             + dot(32, 31, 4, 'fill="#55637e"'), "partitionmanager filelight drive-harddisk-system"),
    "usb": ("blue", box(23, 28, 18, 19, 4) + box(26, 16, 12, 11, 2, SOFT)
            + line("M32 33v8M28.500 38l3.500 3.500 3.500-3.500", 2.6).replace("#fff", "#2f66c0"), "usb-creator-kde"),
    "drivers": ("navy", box(21, 20, 22, 22, 4) + line("M27 15v3M37 15v3M27 44v3M37 44v3M16 26h3M16 36h3M45 26h3M45 36h3", 3)
                + box(27, 26, 10, 10, 2, 'fill="#1b2c58"'), "jockey"),
    "lock": ("navy", box(19, 29, 26, 18, 5) + line("M24 29v-5a8 8 0 0 1 16 0v5") + dot(32, 38, 2.8, 'fill="#1b2c58"'),
             "system-lock-screen kwalletmanager qtpass-icon"),
    "logout": ("peach", line("M31 17H22a4 4 0 0 0-4 4v20a4 4 0 0 0 4 4h9") + line("M29 31h18M40 23.500l7.500 7.500-7.500 7.500"),
               "system-log-out"),
    "restart": ("teal", line("M45 31a13 13 0 1 1-4-9.400") + line("M42.500 14.500v8h-8"), "system-reboot"),
    "shutdown": ("red", line("M32 15v14") + line("M23 21a13.500 13.500 0 1 0 18 0"), "system-shutdown"),
    "sleep": ("violet", solid("M46 35A15.500 15.500 0 0 1 28 16.500 15.500 15.500 0 1 0 46 35z"),
              "system-suspend system-suspend-hibernate system-hibernate"),
    "about": ("blue", dot(32, 20, 3) + line("M32 29v14", 5), "lxqt-about help-about"),
    "desktop": ("rose", box(15, 17, 34, 28, 5) + box(24, 38.5, 16, 3.4, 1.7, 'fill="#c2527c"'),
                "user-desktop plank picom"),
}

TILE = '''<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>
<rect x="4" y="5" width="56" height="56" rx="17" fill="#101a38" fill-opacity=".16"/>
<rect x="4" y="3" width="56" height="56" rx="17" fill="url(#g)"/>
<path d="M4 41c9-7 17-7 27-1s20 5 29-3v5a17 17 0 0 1-17 17H21A17 17 0 0 1 4 42z" fill="#fff" fill-opacity=".12"/>
<path d="M6.500 50c10-5 18-3 27 0s16 2 23-2A17 17 0 0 1 43 59H21A17 17 0 0 1 6.500 50z" fill="#fff" fill-opacity=".13"/>
<rect x="4.750" y="3.750" width="54.500" height="54.500" rx="16.250" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="1.500"/>
{symbol}
</svg>
'''

FOLDER = '''<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>
<path d="M11 12h13c2 0 3.500.700 4.800 2.200L32 18h21a6 6 0 0 1 6 6v24a6 6 0 0 1-6 6H11a6 6 0 0 1-6-6V18a6 6 0 0 1 6-6z" fill="{back}"/>
<rect x="10" y="20" width="44" height="20" rx="3" fill="#fff" fill-opacity=".85"/>
<path d="M11 25h42a6 6 0 0 1 6 6v19a6 6 0 0 1-6 6H11a6 6 0 0 1-6-6V31a6 6 0 0 1 6-6z" fill="url(#g)"/>
<path d="M5 47c10-5 18-4 27 0s18 3 27-2v5a6 6 0 0 1-6 6H11a6 6 0 0 1-6-6z" fill="#fff" fill-opacity=".15"/>
{symbol}
</svg>
'''


def badge(shape):
    """Shrink a tile symbol onto the front of a folder."""
    return f'<g transform="translate(18 27) scale(.44)" opacity=".95">{shape}</g>'


PLACES = {
    "folder": ("", "folder inode-directory folder-open"),
    "home": (solid("M32 15L15 30h5v15h8v-9h8v9h8V30h5z"), "user-home folder-home"),
    "desktop": (box(14, 17, 36, 24, 4) + line("M24 47h16", 4), "folder-desktop"),
    "documents": (line("M18 20h28M18 31h28M18 42h16", 5), "folder-documents folder-document"),
    "downloads": (line("M32 14v22M22 28l10 10 10-10M17 47h30", 5), "folder-download folder-downloads"),
    "music": (line("M27 42V19l18-4v23", 4.500) + dot(22, 42, 6) + dot(40, 38, 6), "folder-music folder-sound"),
    "pictures": (solid("M12 46l13-18 8 9 7-11 14 20z") + dot(21, 20, 5),
                 "folder-pictures folder-picture folder-images folder-image"),
    "videos": (solid("M20 14l28 17-28 17z"), "folder-videos folder-video"),
    "public": (dot(32, 20, 8) + solid("M15 47c0-10 7-16 17-16s17 6 17 16z"), "folder-publicshare folder-public"),
    "templates": (line("M16 16h32v30H16zM16 27h32M28 27v19", 4.500), "folder-templates"),
    "network": (ring(32, 31, 16, 4) + line("M16 31h32M32 15c-9 9-9 23 0 32M32 15c9 9 9 23 0 32", 3.500),
                "folder-network folder-remote network-workgroup"),
}

BIN = '''<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#93a1b8"/><stop offset="1" stop-color="#55637e"/></linearGradient></defs>
{paper}<path d="M12 22h40l-3.200 32a6 6 0 0 1-6 5.400H21.200a6 6 0 0 1-6-5.400z" fill="url(#g)"/>
<path d="M14.400 46c8-4 13-2 19 0s11 1 16.400-2l-1 10a6 6 0 0 1-6 5.400H21.200a6 6 0 0 1-6-5.400z" fill="#fff" fill-opacity=".14"/>
<path d="M25 30l1.200 20M32 30v20M39 30l-1.200 20" fill="none" stroke="#fff" stroke-opacity=".7" stroke-width="3" stroke-linecap="round"/>
<rect x="8" y="16" width="48" height="7" rx="3.500" fill="#6d7b96"/>{lid}
</svg>
'''
LID = '<path d="M25 15v-2a4 4 0 0 1 4-4h6a4 4 0 0 1 4 4v2" fill="none" stroke="#6d7b96" stroke-width="3.500"/>'
PAPER = ('<path d="M17 20l5-12 13 4-3 10z" fill="#f8b98c"/><path d="M31 20l4-14 13 5-3 11z" fill="#e8ecf4"/>')


def save(kind, names, svg):
    folder = out / kind / "scalable"
    folder.mkdir(parents=True, exist_ok=True)
    first, *aliases = names.split()
    (folder / f"{first}.svg").write_text(svg)
    for alias in aliases:
        link = folder / f"{alias}.svg"
        link.unlink(missing_ok=True)
        link.symlink_to(f"{first}.svg")


for colour, symbol, names in APPS.values():
    top, bottom = COLOURS[colour]
    save("apps", names, TILE.format(top=top, bottom=bottom, symbol=symbol))
for symbol, names in PLACES.values():
    save("places", names, FOLDER.format(top="#86b4f0", bottom="#4676c4", back="#355c9f",
                                        symbol=badge(symbol) if symbol else ""))
save("places", "user-trash", BIN.format(paper="", lid=LID))
save("places", "user-trash-full", BIN.format(paper=PAPER, lid=""))

(out / "index.theme").write_text("""[Icon Theme]
Name=Cutelicious
Comment=Original tiles and folders, with Papirus for everything else
Inherits=Papirus,hicolor
Directories=apps/scalable,places/scalable

[apps/scalable]
Context=Applications
Size=64
MinSize=16
MaxSize=512
Type=Scalable

[places/scalable]
Context=Places
Size=64
MinSize=16
MaxSize=512
Type=Scalable
""")
