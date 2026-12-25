#!/usr/bin/env python3
"""Switch Cutementary between light and dark. Usage: mode.py [light|dark|toggle|status]"""
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

HOME = Path.home()
CONFIG = Path(os.environ.get("XDG_CONFIG_HOME") or HOME / ".config")
DATA = Path(os.environ.get("XDG_DATA_HOME") or HOME / ".local/share")


def set_keys(path, sections):
    """Set keys in an INI file line by line, so Qt's escaped values survive."""
    lines = path.read_text().splitlines() if path.exists() else []
    for section, keys in sections.items():
        header = f"[{section}]"
        if header not in lines:
            if lines and lines[-1]:
                lines.append("")
            lines.append(header)
        start = lines.index(header) + 1
        end = next((i for i in range(start, len(lines)) if lines[i].startswith("[")), len(lines))
        body = [l for l in lines[start:end]
                if l.strip() and re.split(r"\s*=", l, maxsplit=1)[0] not in keys]
        body += [f"{k}={v}" for k, v in keys.items()]
        lines[start:end] = body + ([""] if end < len(lines) else [])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")


def current():
    conf = CONFIG / "lxqt/lxqt.conf"
    text = conf.read_text() if conf.exists() else ""
    return "dark" if re.search(r"^theme=Cutementary-Dark$", text, re.M) else "light"


def run(*command):
    if shutil.which(command[0]):
        subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def apply(mode):
    dark = mode == "dark"
    theme = "Cutementary-Dark" if dark else "Cutementary"

    # FeatherPad colours its text area by itself.
    featherpad = CONFIG / "featherpad/fp.conf"
    if dark or featherpad.exists():
        set_keys(featherpad, {"text": {"darkColorScheme": str(dark).lower()}})
    set_keys(CONFIG / "gtk-3.0/settings.ini", {"Settings": {
        "gtk-theme-name": "Arc-Dark" if dark else "Arc",
        "gtk-icon-theme-name": theme,
        "gtk-application-prefer-dark-theme": int(dark)}})
    rc = CONFIG / "openbox/rc.xml"
    if rc.exists():
        # The first <name> in <theme> is the theme; later ones are fonts.
        rc.write_text(re.sub(r"(<theme>.*?<name>).*?(</name>)", rf"\g<1>{theme}\g<2>",
                             rc.read_text(), count=1, flags=re.S))
    # Browsers and GTK 4 apps ask for this one.
    run("gsettings", "set", "org.gnome.desktop.interface", "color-scheme",
        "prefer-dark" if dark else "prefer-light")
    run("gsettings", "set",
        "net.launchpad.plank.dock.settings:/net/launchpad/plank/docks/cutementary/",
        "theme", theme)
    # Last, because the running desktop reloads as soon as this file changes.
    # kvantum-dark uses the dark version of the Kvantum theme (KvArc -> KvArcDark), and
    # the new style name makes open Qt apps change too.
    set_keys(CONFIG / "lxqt/lxqt.conf", {
        "General": {"theme": theme, "icon_theme": theme,
                    "__theme_updated__": int(time.time() * 1000)},
        "Qt": {"style": "kvantum-dark" if dark else "kvantum"}})

    if os.environ.get("DISPLAY"):
        run("openbox", "--reconfigure")
        wallpaper = "cutementary-dark.png" if dark else "cutementary.png"
        run("pcmanfm-qt", "--profile=lxqt", "--set-wallpaper",
            str(DATA / "lxqt-cutementary" / wallpaper), "--wallpaper-mode", "zoom")


if __name__ == "__main__":
    choice = sys.argv[1] if len(sys.argv) > 1 else "toggle"
    if choice == "toggle":
        choice = "light" if current() == "dark" else "dark"
    if choice == "status":
        print(current())
    elif choice in ("light", "dark"):
        apply(choice)
        print(f"Switched to {choice} mode. Reopen apps that still have the old colours.")
    else:
        sys.exit(__doc__)
