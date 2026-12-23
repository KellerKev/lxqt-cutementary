#!/usr/bin/env bash
# Start the Cutementary dock at login.
# Plank aborts without bamfdaemon. After a logout systemd can leave that service
# blocked ("start request repeated too quickly"), so unblock it and wait for it.
set -u

# picom should be up first, for transparency.
for _ in {1..20}; do
    pgrep -u "$(id -u)" -x picom >/dev/null && break
    sleep 0.25
done
sleep 1

for _ in {1..5}; do
    for _ in {1..10}; do
        systemctl --user is-active --quiet bamfdaemon.service && break
        systemctl --user reset-failed bamfdaemon.service 2>/dev/null
        systemctl --user start bamfdaemon.service 2>/dev/null && break
        sleep 1
    done
    plank -n cutementary
    status=$?
    # Done if it was closed or stopped, or if the desktop itself is gone.
    [[ $status -eq 0 || $status -eq 143 ]] && exit 0
    xprop -root _NET_SUPPORTED >/dev/null 2>&1 || exit 0
    sleep 1
done
exit 1
