#!/usr/bin/env python3
"""Make the dark variants from the light themes. Usage: make-dark.py DATA_DIR

Reads the themes in this project and writes Cutelicious-Dark next to the installed
Cutelicious, so a change to the light theme carries over to the dark one.
"""
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = Path(sys.argv[1])

# Light colour -> dark colour. The dark ones match KvArcDark and Arc-Dark.
COLOURS = {
    "f5f6f7": "383c4a",  # active title bar
    "ececef": "2f343f",  # inactive title bar
    "fafafc": "383c4a",  # menus and popups
    "f0f0f4": "3e4351",
    "ececf0": "444a58",  # buttons
    "dedee4": "505666",  # hover
    "e2e2e8": "505666",
    "d4d4d8": "505666",  # borders
    "333333": "dfe3ea",  # text
    "a0a0a8": "7c818c",  # disabled text
    "9a9aa2": "7c818c",
    "555761": "afb8c6",  # window buttons
    "b0b0b8": "6b7180",
    "c4c4ca": "5a6070",
    "b8b8c0": "9aa1b0",
    "0d52bf": "6aaaf0",
}
DOCK = {
    "OuterStrokeColor": "20;;22;;28;;170",
    "FillStartColor": "47;;52;;63;;215",
    "FillEndColor": "47;;52;;63;;215",
    "InnerStrokeColor": "255;;255;;255;;28",
}


def recolour(text):
    # White is a field background in light mode, but it is also text on dark parts.
    text = text.replace("background: #ffffff", "background: #404552")
    return re.sub(r"#([0-9a-f]{6})\b", lambda m: "#" + COLOURS.get(m[1], m[1]), text)


def copy(source, target, change):
    shutil.rmtree(target, ignore_errors=True)
    shutil.copytree(source, target)
    for path in target.rglob("*"):
        if path.suffix == ".qss" or path.name in ("themerc", "dock.theme"):
            path.write_text(change(path.read_text()))


def dock(text):
    for key, value in DOCK.items():
        text = re.sub(rf"^{key}=.*$", f"{key}={value}", text, flags=re.M)
    return text


copy(HERE / "lxqt/Cutelicious", DATA / "lxqt/themes/Cutelicious-Dark", recolour)
copy(HERE / "openbox/Cutelicious", DATA / "themes/Cutelicious-Dark", recolour)
copy(HERE / "plank/Cutelicious", DATA / "plank/themes/Cutelicious-Dark", dock)

# Same tiles and folders, but with light toolbar icons from Papirus-Dark.
icons = DATA / "icons/Cutelicious-Dark"
shutil.rmtree(icons, ignore_errors=True)
shutil.copytree(HERE / "icons/Cutelicious", icons, symlinks=True)
index = icons / "index.theme"
index.write_text(index.read_text()
                 .replace("Name=Cutelicious", "Name=Cutelicious-Dark")
                 .replace("Inherits=Papirus,", "Inherits=Papirus-Dark,Papirus,"))
