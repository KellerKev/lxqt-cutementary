# Cutementary for LXQt

An LXQt look inspired by elementary OS and CutefishOS:

- translucent top bar with an app menu, centred clock and tray
- rounded, self-sizing Plank dock that hides when a window covers it
- light Openbox title bars with the close button on the left
- rounded window corners, soft shadows and short fades through picom
- matching notifications, runner, Qt and GTK themes, Inter font and wallpaper

This is an independent project, not affiliated with elementary or CutefishOS.

## Requirements

Runs on Lubuntu 26.04 with LXQt 2.3, Openbox and picom 12 on X11. It was first
built on Lubuntu 25.04 with LXQt 2.1. Other versions are untested. Lubuntu
already ships everything except Plank:

    sudo apt install plank

On other Ubuntu flavours:

    sudo apt install plank picom qt-style-kvantum qt-style-kvantum-themes arc-theme papirus-icon-theme

On Ubuntu 25.04 the Kvantum packages are called `qt6-style-kvantum` and
`qt6-style-kvantum-themes`.

## Install

    ./install.sh

Then log out and back in. It only changes settings in your home folder, needs no
root, and saves your previous settings to `~/.local/state/lxqt-cutementary/backup`
the first time it runs. If the Inter font is missing, it is fetched with
`apt-get download` and unpacked into `~/.local/share/fonts/inter`.

## Uninstall

    ./uninstall.sh

This puts back the settings saved by the first install, so later changes to the
same files (such as panel edits) are lost.

## Customise

| What | Where |
| --- | --- |
| Top bar and menu colours | `lxqt/Cutementary/lxqt-panel.qss` |
| Dock colours and shape | `plank/Cutementary/dock.theme` |
| Title bars | `openbox/Cutementary/openbox-3/themerc` |
| Corners, shadows, fades | `picom/picom.conf` |
| Dock size, starting apps, fonts | `bin/configure.py` |
| Wallpaper | `bin/make-wallpaper.py` |

Run `./install.sh` again after editing. To change the apps in the dock, drag icons
in, out or around; running the installer again keeps your arrangement.

## License

Copyright 2026 Kevin Keller. Licensed under the [Apache License 2.0](LICENSE).
