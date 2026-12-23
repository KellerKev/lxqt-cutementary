# Cutementary for LXQt

An LXQt look inspired by elementary OS and CutefishOS:

- translucent top bar with an app menu, centred clock and tray
- rounded, auto-hiding dock with launchers and running apps
- light Openbox title bars with the close button on the left
- rounded window corners, soft shadows and short fades through picom
- matching notifications, runner, Qt and GTK themes, Inter font and wallpaper

This is an independent project, not affiliated with elementary or CutefishOS.

## Requirements

Runs on Lubuntu 26.04 with LXQt 2.3, Openbox and picom 12 on X11. It was first
built on Lubuntu 25.04 with LXQt 2.1. Other versions are untested. Lubuntu already ships everything needed; elsewhere:

    sudo apt install picom qt-style-kvantum qt-style-kvantum-themes arc-theme papirus-icon-theme

On Ubuntu 25.04 the Kvantum packages are called `qt6-style-kvantum` and
`qt6-style-kvantum-themes`.

## Install

    ./install.sh

Then log out and back in. It only changes files in your home folder, needs no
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
| Panel, dock and menu colours | `lxqt/Cutementary/lxqt-panel.qss` |
| Title bars | `openbox/Cutementary/openbox-3/themerc` |
| Corners, shadows, fades | `picom/picom.conf` |
| Dock apps, sizes, fonts | `bin/configure.py` |
| Wallpaper | `bin/make-wallpaper.py` |

Run `./install.sh` again after editing.

## License

Copyright 2026 Kevin Keller. Licensed under the [Apache License 2.0](LICENSE).
