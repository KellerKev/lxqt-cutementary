#!/usr/bin/env bash
# Install Cutementary for the current user. No root needed; undo with ./uninstall.sh
# Usage: ./install.sh [--light|--dark]   (default: keep the current mode, light at first)
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
config=${XDG_CONFIG_HOME:-$HOME/.config}
data=${XDG_DATA_HOME:-$HOME/.local/share}
backup=${XDG_STATE_HOME:-$HOME/.local/state}/lxqt-cutementary/backup
files=(lxqt/lxqt.conf lxqt/panel.conf Kvantum/kvantum.kvconfig gtk-3.0/settings.ini
       openbox/rc.xml picom.conf)

case ${1:-} in
    --dark) mode=dark ;;
    --light) mode=light ;;
    "") mode=$(python3 "$here/bin/mode.py" status) ;;
    *) echo "Usage: ./install.sh [--light|--dark]" >&2; exit 2 ;;
esac

if ! command -v plank >/dev/null; then
    echo "Plank is needed for the dock. Install it first: sudo apt install plank" >&2
    exit 1
fi
for path in /usr/share/Kvantum/{KvArc,KvArcDark} /usr/share/themes/{Arc,Arc-Dark}/gtk-3.0 \
            /usr/share/icons/{Papirus,Papirus-Dark}/index.theme; do
    [[ -e $path ]] || echo "Warning: $path is missing, see Requirements in README.md" >&2
done

# Keep only the first backup, so re-running never overwrites the original settings.
if [[ ! -d $backup ]]; then
    mkdir -p "$backup"
    for f in "${files[@]}"; do
        if [[ -e $config/$f ]]; then
            mkdir -p "$backup/$(dirname "$f")"
            cp -p "$config/$f" "$backup/$f"
        else
            echo "$f" >> "$backup/.created"
        fi
    done
    sed -n 's/^Wallpaper=//p' "$config/pcmanfm-qt/lxqt/settings.conf" 2>/dev/null \
        | head -n1 > "$backup/.wallpaper" || true
    echo "Backed up current settings to $backup"
fi

# Added later than the rest of the backup, so it has its own check.
if [[ ! -e $backup/.color-scheme ]]; then
    gsettings get org.gnome.desktop.interface color-scheme > "$backup/.color-scheme" 2>/dev/null || true
fi

mkdir -p "$data/lxqt/themes" "$data/themes" "$data/plank/themes" "$data/lxqt-cutementary" "$config"
cp -r "$here/lxqt/Cutementary" "$data/lxqt/themes/"
cp -r "$here/openbox/Cutementary" "$data/themes/"
cp -r "$here/plank/Cutementary" "$data/plank/themes/"
rm -rf "$data/icons/Cutementary"
mkdir -p "$data/icons"
cp -a "$here/icons/Cutementary" "$data/icons/"
python3 "$here/bin/make-dark.py" "$data"
cp "$here"/wallpapers/*.png "$here/bin/start-dock.sh" "$here/bin/mode.py" "$data/lxqt-cutementary/"
mkdir -p "$data/applications"
cat > "$data/applications/cutementary-mode.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Switch Light/Dark Mode
Name[de]=Hell/Dunkel umschalten
Name[nl]=Licht/donker wisselen
Comment=Switch the Cutementary look between light and dark
Exec=python3 "$data/lxqt-cutementary/mode.py" toggle
Icon=preferences-desktop-theme
Categories=Settings;DesktopSettings;Qt;LXQt;
OnlyShowIn=LXQt;
EOF
cp "$here/picom/picom.conf" "$config/picom.conf"

has_inter() { [[ -n $(fc-list "Inter" family) ]]; }
if ! has_inter; then
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    if (cd "$tmp" && apt-get download fonts-inter >/dev/null 2>&1) \
        && dpkg-deb -x "$tmp"/fonts-inter_*.deb "$tmp/x"; then
        mkdir -p "$data/fonts/inter"
        find "$tmp/x" -type f \( -name '*.otf' -o -name '*.ttf' -o -name '*.ttc' \) \
            -exec cp {} "$data/fonts/inter/" \;
        fc-cache -f "$data/fonts"
    fi
fi
font=Ubuntu
if has_inter; then font=Inter; fi
echo "Using font: $font"

python3 "$here/bin/configure.py" "$font" "$mode"

# Reload what can be reloaded in place; the panel layout is read at login.
if [[ -n ${DISPLAY:-} ]]; then
    pkill -USR1 -u "$USER" -x picom || true
    if ! pgrep -u "$USER" -f '^plank -n cutementary$' >/dev/null; then
        setsid -f "$data/lxqt-cutementary/start-dock.sh" >/dev/null 2>&1 || true
    fi
fi
echo "Done. Log out and back in to see everything."
echo "For the matching login screen and boot splash: sudo ./install-system.sh"
