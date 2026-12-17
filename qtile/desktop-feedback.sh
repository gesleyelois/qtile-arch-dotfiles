#!/bin/sh
# Serialize key repeats so that older readings never replace newer ones.
export LC_ALL=C
exec 9>"${XDG_RUNTIME_DIR:?}/qtile-feedback.lock"
flock 9 || exit 1
action=$1
tag=${action%%-*}

notify() {
    notify-send -a "Qtile controls" -t 1700 -h "string:x-dunst-stack-tag:qtile-$tag" "$@"
}

fail() {
    notify "$title" "$1"
    exit 1
}

level() {
    case "$1" in ''|*[!0-9]*) fail "Could not read the current level" ;; esac
    bar=$1
    [ "$bar" -le 100 ] || bar=100
    notify -h "int:value:$bar" "$title" "$1%"
}

case "$action" in
    volume-up|volume-down|volume-mute)
        title="Output volume"
        case "$action" in
            volume-up) pactl set-sink-volume @DEFAULT_SINK@ +5% ;;
            volume-down) pactl set-sink-volume @DEFAULT_SINK@ -5% ;;
            volume-mute) pactl set-sink-mute @DEFAULT_SINK@ toggle ;;
        esac || fail "Could not adjust the default output"
        case "$(pactl get-sink-mute @DEFAULT_SINK@)" in
            "Mute: yes") title="Audio muted" ;;
            "Mute: no") [ "$action" != volume-mute ] || title="Audio unmuted" ;;
            *) fail "Could not verify the mute state" ;;
        esac
        value=$(pactl get-sink-volume @DEFAULT_SINK@ | awk -F/ 'NR==1 {gsub(/[ %]/,"",$2);print $2}')
        level "$value"
        ;;
    microphone)
        title="Microphone"
        pactl set-source-mute @DEFAULT_SOURCE@ toggle || fail "Could not change the default input"
        case "$(pactl get-source-mute @DEFAULT_SOURCE@)" in
            "Mute: yes") notify "$title" "Muted" ;;
            "Mute: no") notify "$title" "Unmuted" ;;
            *) fail "Could not verify the microphone state" ;;
        esac
        ;;
    brightness-up|brightness-down)
        title="Screen brightness"
        step=+10%
        [ "$action" != brightness-down ] || step=10%-
        result=$(brightnessctl -m -c backlight set "$step") || fail "Could not adjust the backlight"
        value=$(printf '%s\n' "$result" | cut -d, -f4)
        level "${value%?}"
        ;;
    notifications)
        title="Notifications"
        dunstctl set-paused toggle || fail "Could not change notification settings"
        case "$(dunstctl is-paused)" in
            true) notify "$title" "Paused · Super + D to resume" ;;
            false) notify "$title" "Resumed" ;;
            *) fail "Could not verify notification settings" ;;
        esac
        ;;
    *) exit 2 ;;
esac
