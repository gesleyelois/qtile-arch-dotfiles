#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
case "${1:-}" in
    native|apps|foreign|snap|npm) profile=$1 ;;
    *) echo "Usage: scripts/restore-apps.sh native|apps|foreign|snap|npm [--install]" >&2; exit 2 ;;
esac
mapfile -t packages < "packages/$profile.txt"
if [[ ${2:-} != --install ]]; then
    printf '%s\n' "${packages[@]}"
    echo 'Review the list before using --install.'
    exit
fi
case "$profile" in
    native|apps) sudo pacman -S --needed -- "${packages[@]}" ;;
    foreign) yay -S --needed -- "${packages[@]}" ;;
    npm) npm install --global --prefix "$HOME/.local" "${packages[@]}" ;;
    snap)
        for app in "${packages[@]}"; do
            flags=()
            if [[ $app == intellij-idea-ultimate ]]; then flags+=(--classic); fi
            sudo snap install "$app" "${flags[@]}"
        done ;;
esac
