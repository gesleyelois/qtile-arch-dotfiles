#!/bin/sh

# Give Xorg a moment to register the NVIDIA provider after login. If the
# connector is physically unplugged, do not delay the local-only startup.
max_attempts=1
for status_file in /sys/class/drm/card*-HDMI-A-*/status; do
    [ -r "$status_file" ] || continue
    if [ "$(cat "$status_file")" = "connected" ]; then
        max_attempts=12
        break
    fi
done

attempt=0
while [ "$attempt" -lt "$max_attempts" ]; do
    providers=$(xrandr --listproviders 2>/dev/null) || exit 0
    nvidia_provider=$(printf '%s\n' "$providers" | sed -n 's/.*name:\(NVIDIA[^ ]*\).*/\1/p' | head -n 1)
    if [ -n "$nvidia_provider" ]; then
        xrandr --setprovideroutputsource "$nvidia_provider" modesetting 2>/dev/null || true
    fi
    external=$(xrandr --query 2>/dev/null | awk '$2 == "connected" && $1 !~ /^(eDP|LVDS|DSI)/ { print $1; exit }')
    [ -n "$external" ] && break
    attempt=$((attempt + 1))
    sleep 0.5
done

internal=$(xrandr --query | awk '$2 == "connected" && $1 ~ /^(eDP|LVDS|DSI)/ { print $1; exit }')

if [ -n "$external" ] && [ -n "$internal" ]; then
    # The 55-inch TV sits physically above the laptop. 1440p/60 provides
    # a sharper picture while Picom and the balanced CPU profile limit heat.
    # Center the 1920-pixel laptop panel under the 2560-pixel TV.
    xrandr --output "$external" --mode 2560x1440 --rate 59.95 --pos 0x0 \
        --output "$internal" --primary --mode 1920x1080 --rate 144 --pos 320x1440 2>/dev/null || \
    xrandr --output "$external" --auto --above "$internal"
else
    # HDMI was removed: restore the laptop panel at the origin and disable
    # disconnected external outputs so the X11 desktop shrinks correctly.
    if [ -n "$internal" ]; then
        xrandr --output "$internal" --primary --mode 1920x1080 --rate 144 --pos 0x0
    fi
    xrandr --query | awk '$2 == "disconnected" { print $1 }' | while read -r output; do
        xrandr --output "$output" --off 2>/dev/null || true
    done
fi
