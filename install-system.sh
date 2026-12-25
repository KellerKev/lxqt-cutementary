#!/usr/bin/env bash
# Install the Cutelicious login screen (SDDM) and boot splash (Plymouth).
#   sudo ./install-system.sh            install
#   sudo ./install-system.sh --remove   go back to the previous ones
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
sddm=/usr/share/sddm/themes/cutelicious
splash=/usr/share/plymouth/themes/cutelicious
conf=/etc/sddm.conf.d/zz-cutelicious.conf

[[ $EUID -eq 0 ]] || { echo "Run this with sudo" >&2; exit 1; }

if [[ ${1:-} == --remove ]]; then
    rm -f "$conf"
    update-alternatives --remove default.plymouth "$splash/cutelicious.plymouth"
    rm -rf "$sddm" "$splash"
    update-initramfs -u
    echo "Removed. The previous login screen and boot splash are back."
    exit 0
fi

for path in /usr/bin/sddm-greeter-qt6 /usr/share/plymouth/themes/spinner/entry.png \
    /usr/lib/*/plymouth/two-step.so; do
    [[ -e $path ]] || { echo "Missing $path, see Requirements in README.md" >&2; exit 1; }
done

rm -rf "$sddm" "$splash"
install -d "$sddm/fonts" "$splash" /etc/sddm.conf.d
install -m 644 "$here"/sddm/cutelicious/* "$sddm/"
install -m 644 "$here/wallpapers/cutelicious.png" "$sddm/background.png"
# The login screen cannot read home folders, so it gets its own copy of Inter.
fonts=$(getent passwd "${SUDO_USER:-root}" | cut -d: -f6)/.local/share/fonts/inter
for dir in "$fonts" /usr/share/fonts/opentype/inter; do
    if [[ -f $dir/Inter-Regular.otf ]]; then
        install -m 644 "$dir"/Inter-{Regular,SemiBold,Light}.otf "$sddm/fonts/"
        break
    fi
done
printf '[Theme]\nCurrent=cutelicious\n' > "$conf"

install -m 644 "$here"/plymouth/cutelicious/* "$splash/"
# Widgets for disk passwords come from Plymouth's own spinner theme.
for f in bullet entry lock capslock keyboard; do
    src=/usr/share/plymouth/themes/spinner/$f.png
    [[ ! -e $src ]] || install -m 644 "$src" "$splash/"
done
update-alternatives --install /usr/share/plymouth/themes/default.plymouth default.plymouth \
    "$splash/cutelicious.plymouth" 200
update-initramfs -u
echo "Done. You will see the login screen after logging out and the splash at the next boot."
