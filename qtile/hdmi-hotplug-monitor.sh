#!/bin/sh

hdmi_state() {
    for status_file in /sys/class/drm/card*-HDMI-A-*/status; do
        [ -r "$status_file" ] || continue
        if [ "$(cat "$status_file")" = "connected" ]; then
            printf 'connected\n'
            return
        fi
    done
    printf 'disconnected\n'
}

# The user service can start before Xorg. Wait until the session is ready.
until xrandr --query >/dev/null 2>&1 && pactl info >/dev/null 2>&1; do
    sleep 1
done

handler="$HOME/.config/qtile/handle-hdmi-hotplug.sh"
previous=$(hdmi_state)
"$handler" initial

while :; do
    sleep 2
    current=$(hdmi_state)
    if [ "$current" != "$previous" ]; then
        # Debounce electrical and audio-device initialization.
        sleep 1
        current=$(hdmi_state)
        "$handler" hotplug
        previous=$current
    fi
done
