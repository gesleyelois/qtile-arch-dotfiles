#!/bin/sh
if command -v nmtui >/dev/null && systemctl is-active --quiet NetworkManager; then
    exec nmtui
fi
if ! systemctl is-active --quiet iwd; then
    notify-send 'Wi-Fi' 'Start iwd or configure NetworkManager with nmtui.'
    exit 1
fi
for path in /sys/class/net/*; do
    if [ -d "$path/wireless" ] || [ -d "$path/phy80211" ]; then
        dev=${path##*/}
        printf 'List networks: station %s get-networks\nConnect: station %s connect "SSID"\n' "$dev" "$dev"
        iwctl station "$dev" scan
        iwctl station "$dev" get-networks
        exec iwctl
    fi
done
notify-send 'Wi-Fi' 'No wireless interface detected.'
