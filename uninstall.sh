#!/usr/bin/env bash
# Restore the settings that were in place before the first ./install.sh
set -euo pipefail

config=${XDG_CONFIG_HOME:-$HOME/.config}
data=${XDG_DATA_HOME:-$HOME/.local/share}
state=${XDG_STATE_HOME:-$HOME/.local/state}/lxqt-cutementary
backup=$state/backup

[[ -d $backup ]] || { echo "No backup found in $backup" >&2; exit 1; }

(cd "$backup" && find . -type f ! -name .created ! -name .wallpaper -print0) \
    | while IFS= read -r -d '' f; do cp -p "$backup/$f" "$config/$f"; done
if [[ -f $backup/.created ]]; then
    while IFS= read -r f; do rm -f "${config:?}/$f"; done < "$backup/.created"
fi

rm -f "$config/autostart/cutementary-dock.desktop"
gsettings reset-recursively \
    net.launchpad.plank.dock.settings:/net/launchpad/plank/docks/cutementary/ 2>/dev/null || true

if [[ -n ${DISPLAY:-} ]]; then
    pkill -u "$USER" -f 'lxqt-cutementary/start-dock.sh$' || true
    pkill -u "$USER" -f '^plank -n cutementary$' || true
    wallpaper=$(cat "$backup/.wallpaper" 2>/dev/null || true)
    [[ -z $wallpaper ]] || pcmanfm-qt --profile=lxqt --set-wallpaper "$wallpaper" || true
    openbox --reconfigure || true
    pkill -USR1 -u "$USER" -x picom || true
fi

rm -rf "${config:?}/plank/cutementary" "${data:?}/plank/themes/Cutementary"
rm -rf "${data:?}/lxqt/themes/Cutementary" "$data/themes/Cutementary" "$data/lxqt-cutementary" \
    "$data/icons/Cutementary"
mv "$backup" "$state/restored-$(date +%Y%m%d-%H%M%S)"
echo "Restored. Log out and back in to get the old panel. The Inter font was left installed."
