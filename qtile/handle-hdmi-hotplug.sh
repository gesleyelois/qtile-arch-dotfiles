#!/bin/sh

# Serialize RandR/audio changes because one cable event can emit several
# notifications in quick succession.
lock_file="${XDG_RUNTIME_DIR:-/tmp}/qtile-hdmi-hotplug.lock"
exec 9>"$lock_file"
flock -n 9 || exit 0

event_type=${1:-hotplug}
display_script="$HOME/.config/qtile/setup-displays.sh"
picom_config="$HOME/.config/picom/picom.conf"

"$display_script"

external=$(xrandr --query 2>/dev/null | awk '$2 == "connected" && $1 !~ /^(eDP|LVDS|DSI)/ { print $1; exit }')

switch_sink() {
    sink_pattern=$1
    attempt=0
    sink=""
    while [ "$attempt" -lt 20 ]; do
        sink=$(pactl list short sinks 2>/dev/null | awk -v pattern="$sink_pattern" '$2 ~ pattern { print $2; exit }')
        [ -n "$sink" ] && break
        attempt=$((attempt + 1))
        sleep 0.5
    done

    [ -n "$sink" ] || return 0
    pactl set-default-sink "$sink"
    pactl list short sink-inputs | awk '{ print $1 }' | while read -r input; do
        pactl move-sink-input "$input" "$sink" 2>/dev/null || true
    done
}

if [ -n "$external" ]; then
    pkill -x picom 2>/dev/null || true
    switch_sink 'pci-0000_01_00.1.*hdmi'
    # Keep HDMI powered while preserving the same X11 idle lock as the laptop.
    xset s 600 600
    xset s noblank
    xset -dpms
else
    switch_sink 'pci-0000_00_1f.3.*analog-stereo'
    pgrep -x picom >/dev/null 2>&1 || picom --config "$picom_config" --daemon
    # Restore the normal 10-minute inactivity timeout on the laptop.
    xset s 600 600
    xset s blank
    xset +dpms
    xset dpms 600 600 600
fi

# Report the active mode and default output, not the requested settings.
if [ "$event_type" = hotplug ]; then
    if [ -n "$external" ]; then
        title="External display connected"
        mode=$(xrandr --query | awk -v output="$external" '
            /^[^ ]/ { selected = ($1 == output) }
            selected && /[*]/ { print $1; exit }')
        video="${mode:-No active video mode}"
    else
        title="External display disconnected"
        video="Laptop display"
    fi
    case "$(pactl get-default-sink)" in
        *hdmi*) audio="HDMI" ;;
        *analog-stereo*) audio="Analog stereo" ;;
        *bluez*) audio="Bluetooth" ;;
        *) audio="Unknown" ;;
    esac
    notify-send -a HDMI -h string:x-dunst-stack-tag:qtile-display \
        "$title" "$video · Default audio: $audio"
fi

# Qtile must rebuild its Screen objects after the XRandR geometry changes.
# A Qtile restart preserves all client applications and windows.
if [ "$event_type" = "hotplug" ] && pgrep -x qtile >/dev/null 2>&1; then
    qtile cmd-obj -o cmd -f restart >/dev/null 2>&1 || true
    sleep 3
    if [ -n "$external" ]; then
        qtile cmd-obj -o cmd -f eval -a 'self.groups_map["1"].toscreen(1)' >/dev/null 2>&1 || true
    fi
fi
