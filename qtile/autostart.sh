#!/bin/sh

# Reverse PRIME already composites frames across two GPUs. Avoid running a
# second compositor while an external monitor is connected.
if ! xrandr --query 2>/dev/null | awk '$2 == "connected" && $1 !~ /^(eDP|LVDS|DSI)/ { found=1 } END { exit !found }'; then
    pgrep -u "$(id -u)" -x picom >/dev/null 2>&1 || picom --config "$HOME/.config/picom/picom.conf" --daemon
fi

for image in "$HOME/Pictures/nord-wave.png" "$HOME/Pictures/Imagens/Diversos/nord-wave.png"; do
    if [ -r "$image" ]; then
        feh --no-fehbg --bg-scale "$image" &
        break
    fi
done

if ! pgrep -u "$(id -u)" -x flameshot >/dev/null 2>&1; then
    "$HOME/.local/bin/flameshot" &
fi

"$HOME/.config/qtile/start-lock.sh" &
