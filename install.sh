#!/usr/bin/env bash
# Install Cutementary for the current user. No root needed; undo with ./uninstall.sh
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
config=${XDG_CONFIG_HOME:-$HOME/.config}
data=${XDG_DATA_HOME:-$HOME/.local/share}
backup=${XDG_STATE_HOME:-$HOME/.local/state}/lxqt-cutementary/backup
files=(lxqt/lxqt.conf lxqt/panel.conf Kvantum/kvantum.kvconfig gtk-3.0/settings.ini
       openbox/rc.xml picom.conf)

if ! command -v plank >/dev/null; then
    echo "Plank is needed for the dock. Install it first: sudo apt install plank" >&2
    exit 1
fi
for path in /usr/share/Kvantum/KvArc /usr/share/themes/Arc/gtk-3.0 /usr/share/icons/Papirus/index.theme; do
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

mkdir -p "$data/lxqt/themes" "$data/themes" "$data/plank/themes" "$data/lxqt-cutementary" "$config"
cp -r "$here/lxqt/Cutementary" "$data/lxqt/themes/"
cp -r "$here/openbox/Cutementary" "$data/themes/"
cp -r "$here/plank/Cutementary" "$data/plank/themes/"
rm -rf "$data/icons/Cutementary"
mkdir -p "$data/icons"
cp -a "$here/icons/Cutementary" "$data/icons/"
cp "$here/wallpapers/cutementary.png" "$here/bin/start-dock.sh" "$data/lxqt-cutementary/"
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

python3 "$here/bin/configure.py" "$font"

# Reload what can be reloaded in place; the panel layout is read at login.
if [[ -n ${DISPLAY:-} ]]; then
    openbox --reconfigure || true
    pkill -USR1 -u "$USER" -x picom || true
    pcmanfm-qt --profile=lxqt --set-wallpaper "$data/lxqt-cutementary/cutementary.png" \
        --wallpaper-mode zoom || true
    if ! pgrep -u "$USER" -f '^plank -n cutementary$' >/dev/null; then
        setsid -f "$data/lxqt-cutementary/start-dock.sh" >/dev/null 2>&1 || true
    fi
fi
echo "Done. Log out and back in to see everything."
echo "For the matching login screen and boot splash: sudo ./install-system.sh"
