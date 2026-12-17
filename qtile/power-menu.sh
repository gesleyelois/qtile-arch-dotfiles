#!/bin/sh
choice=$(printf '%s\n' Suspender 'Sair do Qtile' Reiniciar Desligar | rofi -dmenu -no-custom -p Energia) || exit
printf '%s\n' Cancelar Confirmar | rofi -dmenu -no-custom -p "$choice?" | grep -qx Confirmar || exit
case "$choice" in
    Suspender) systemctl suspend ;;
    'Sair do Qtile') qtile cmd-obj -o cmd -f shutdown ;;
    Reiniciar) systemctl reboot ;;
    Desligar) systemctl poweroff ;;
esac
