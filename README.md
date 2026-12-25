# Cutementary for LXQt

![Desktop with the top bar, dock and wallpaper](screenshots/desktop.png)

An LXQt look inspired by elementary OS and CutefishOS:

- translucent top bar with an app menu, centred clock and tray
- rounded, self-sizing Plank dock that hides when a window covers it
- light Openbox title bars with the close button on the left
- rounded window corners, soft shadows and short fades through picom
- matching notifications, runner, Qt and GTK themes, Inter font and wallpaper
- original app and folder icons, with light tray icons for the dark bar
- light and dark mode, switched from the menu
- optional login screen (SDDM) and boot splash (Plymouth)

## Screenshots

File manager and text editor:

![File manager and text editor windows with rounded corners](screenshots/windows.png)

Dark mode:

![The same windows in dark mode, with a night wallpaper](screenshots/dark.png)

Optional login screen:

![Login screen with clock and password field](screenshots/login.png)

## Makes old hardware shine again

Cutementary is built and used every day on an Odys Winbook 14, a budget laptop
with 4 GB of RAM and Intel HD 500 graphics. With Lubuntu underneath, it gives
small, older machines like this a fresh, modern desktop. Effects are kept light:
no blur, short fades, and a picom backend that is easy on weak graphics chips.

If white windows flicker on a laptop like this, see
[Troubleshooting](#troubleshooting).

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

The app and folder icons are original drawings made for this project. Apps with a
logo of their own keep it, and everything else, including the tray, comes from
Papirus.

### Dark mode

Pick "Switch Light/Dark Mode" under Preferences in the app menu, or run:

    python3 ~/.local/share/lxqt-cutementary/mode.py dark    # or: light, toggle

You can also install straight into it with `./install.sh --dark`. The panel, dock,
title bars, wallpaper and open Qt apps change at once. GTK 3 apps and FeatherPad
change when you reopen them. Browsers and other apps that follow the system
setting are told as well. The login screen and boot splash look the same in both modes.

### Login screen and boot splash

    sudo ./install-system.sh

This one does need root. It adds a theme for SDDM and one for Plymouth, makes
them the default and rebuilds the boot image. It needs `sddm`,
`plymouth-theme-spinner` and Qt 6. To go back:

    sudo ./install-system.sh --remove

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
| Dark mode colours | `bin/make-dark.py` |
| Corners, shadows, fades | `picom/picom.conf` |
| Dock size, starting apps, fonts | `bin/configure.py` |
| Wallpaper | `bin/make-wallpaper.py` |
| Icons | `bin/make-icons.py` |
| Login screen | `sddm/cutementary/` |
| Boot splash | `plymouth/cutementary/`, `bin/make-splash.py` |

Run `./install.sh` again after editing. To change the apps in the dock, drag icons
in, out or around; running the installer again keeps your arrangement.

## Troubleshooting

### White areas flicker on Intel graphics

If plain white windows flicker in every app, not just the browser, turn off the
Intel driver's framebuffer compression. This stopped the flicker on the Odys
Winbook 14 (Intel HD 500, Apollo Lake, kernel 7.0). The installer does not change this setting. To turn it off:

    echo 'GRUB_CMDLINE_LINUX_DEFAULT="$GRUB_CMDLINE_LINUX_DEFAULT i915.enable_fbc=0"' | sudo tee /etc/default/grub.d/i915-fbc.cfg
    sudo update-grub

Then restart. It uses slightly more power. To undo it, delete that file, run
`sudo update-grub` and restart. If the flicker stays, check the panel with an
external monitor or another operating system.

## License

Copyright 2026 Kevin Keller. Licensed under the [Apache License 2.0](LICENSE).
