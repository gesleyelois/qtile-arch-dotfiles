#!/bin/sh
# Use the existing X11 idle timeout and lock before suspend.
if ! pgrep -u "$(id -u)" -x xss-lock >/dev/null; then
    xset s 600 600 || exit 1
    exec xss-lock --transfer-sleep-lock -- i3lock --nofork --color=0f1115
fi
