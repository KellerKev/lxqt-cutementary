#!/usr/bin/env python3
"""Apply Cutementary settings to the user's config files, leaving other keys alone."""
import os
import re
import subprocess
import sys
from pathlib import Path

HOME = Path.home()
CONFIG = Path(os.environ.get("XDG_CONFIG_HOME") or HOME / ".config")
DOCK = "cutementary"
FONT = sys.argv[1] if len(sys.argv) > 1 else "Ubuntu"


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


def desktop_file(*names):
    for name in names:
        path = Path("/usr/share/applications") / name
        if path.exists():
            return str(path)
    return None


def drop_sections(path, names):
    """Remove whole INI sections."""
    keep, out = True, []
    for line in path.read_text().splitlines():
        if line.startswith("["):
            keep = line.strip("[]") not in names
        if keep:
            out.append(line)
    path.write_text("\n".join(out).rstrip("\n") + "\n")


def panel():
    conf = CONFIG / "lxqt/panel.conf"
    set_keys(conf, {
        "General": {"panels": "panel1"},
        "panel1": {
            "plugins": "fancymenu, desktopswitch, spacer-left, worldclock, spacer-right, "
                       "mount, volume, tray, statusnotifier",
            "position": "Top", "alignment": 0, "width": 100, "width-percent": "true",
            "panelSize": 30, "iconSize": 18, "lineCount": 1,
            "hidable": "false", "reserve-space": "true",
        },
        "fancymenu": {"type": "fancymenu", "alignment": "Left", "showText": "true",
                      "text": "Apps"},
        "spacer-left": {"type": "spacer", "alignment": "Left", "expandable": "true",
                        "spaceType": "invisible"},
        "spacer-right": {"type": "spacer", "alignment": "Right", "expandable": "true",
                         "spaceType": "invisible"},
        "worldclock": {"type": "worldclock", "alignment": "Left", "formatType": "custom",
                       "useAdvancedManualFormat": "true",
                       "customFormat": "\"ddd d. MMM   HH:mm\""},
    })
    # Earlier versions used an LXQt panel as the dock.
    drop_sections(conf, {"dock", "docklaunch", "docktasks"})


def dock():
    """Set up a separate Plank dock, so an existing "dock1" is left alone."""
    launchers = CONFIG / "plank" / DOCK / "launchers"
    settings = {"theme": "Cutementary", "position": "bottom", "alignment": "center",
                "icon-size": 44, "hide-mode": "intelligent"}
    if not launchers.exists():  # keep the user's own arrangement on later runs
        wanted = [
            desktop_file("pcmanfm-qt.desktop"),
            desktop_file("google-chrome.desktop", "firefox.desktop", "firefox_firefox.desktop",
                         "org.kde.falkon.desktop"),
            desktop_file("qterminal.desktop"),
            desktop_file("featherpad.desktop"),
            desktop_file("libreoffice-writer.desktop"),
            desktop_file("org.kde.discover.desktop"),
            desktop_file("lxqt-config.desktop"),
        ]
        launchers.mkdir(parents=True)
        items = []
        for app in filter(None, wanted):
            name = Path(app).stem + ".dockitem"
            (launchers / name).write_text(f"[PlankDockItemPreferences]\nLauncher=file://{app}\n")
            items.append(name)
        settings["dock-items"] = str(items)
    schema = f"net.launchpad.plank.dock.settings:/net/launchpad/plank/docks/{DOCK}/"
    for key, value in settings.items():
        subprocess.run(["gsettings", "set", schema, key, str(value)], check=True)

    autostart = CONFIG / "autostart/cutementary-dock.desktop"
    autostart.parent.mkdir(parents=True, exist_ok=True)
    # The short wait lets picom start first, which Plank needs for transparency.
    autostart.write_text("[Desktop Entry]\nType=Application\nName=Cutementary dock\n"
                         f"Exec=sh -c \"sleep 2; exec plank -n {DOCK}\"\n"
                         "Icon=plank\nOnlyShowIn=LXQt;\n")


def openbox():
    target = CONFIG / "openbox/rc.xml"
    if target.exists():
        source = target
    else:
        dirs = os.environ.get("XDG_CONFIG_DIRS", "/etc/xdg").split(":")
        source = next((p for p in (Path(d) / "openbox/rc.xml" for d in dirs) if p.exists()), None)
        if source is None:
            print("No Openbox rc.xml found, skipping window decorations")
            return
    text = source.read_text()

    def patch(match):
        theme = re.sub(r"(<font\b.*?<name>).*?(</name>)", rf"\g<1>{FONT}\g<2>", match[0], flags=re.S)
        theme = re.sub(r"(<size>).*?(</size>)", r"\g<1>10\g<2>", theme)
        # The first <name> outside a <font> block is the theme name.
        theme = re.sub(r"<name>.*?</name>", "<name>Cutementary</name>", theme, count=1)
        return re.sub(r"<titleLayout>.*?</titleLayout>", "<titleLayout>CLIM</titleLayout>", theme)

    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(re.sub(r"<theme>.*?</theme>", patch, text, count=1, flags=re.S))


set_keys(CONFIG / "lxqt/lxqt.conf", {
    "General": {"theme": "Cutementary", "icon_theme": "Cutementary"},
    "Qt": {"style": "kvantum", "font": f'"{FONT},10,-1,5,50,0,0,0,0,0"'},
})
set_keys(CONFIG / "Kvantum/kvantum.kvconfig", {"General": {"theme": "KvArc"}})
set_keys(CONFIG / "gtk-3.0/settings.ini", {"Settings": {
    "gtk-theme-name": "Arc", "gtk-icon-theme-name": "Cutementary", "gtk-font-name": f"{FONT} 10"}})
panel()
dock()
openbox()
