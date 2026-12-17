#!/usr/bin/env bash
set -euo pipefail
root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd -P)
cd "$root"
packages=yes
nitro=no
apps=no
for arg in "$@"; do
    case "$arg" in
        --no-packages) packages=no ;;
        --nitro) nitro=yes ;;
        --apps) apps=yes ;;
        -h|--help) echo "Usage: scripts/install.sh [--apps] [--nitro] [--no-packages]"; exit ;;
        *) echo "Unknown argument: $arg" >&2; exit 2 ;;
    esac
done
if (( EUID == 0 )); then echo "Run as your desktop user, without sudo." >&2; exit 1; fi
if [[ $packages == yes ]]; then
    files=(packages/desktop.txt)
    if [[ $apps == yes ]]; then files+=(packages/apps.txt); fi
    mapfile -t pkgs < <(sort -u "${files[@]}")
    sudo pacman -S --needed -- "${pkgs[@]}"
fi

# Validate before replacing the current session configuration.
qtile check -c "$root/qtile/config.py"
mkdir -p "$HOME/.local/state/qtile-backup"
backup=$(mktemp -d "$HOME/.local/state/qtile-backup/install-XXXXXXXX")
echo "Backup: $backup"
deploy() {
    local src=$1 rel=$2 dest="$HOME/$2"
    if [[ -e $dest || -L $dest ]]; then
        if [[ $src -ef $dest ]]; then return; fi
        if [[ -f $dest && ! -L $dest && -f $src ]] && cmp -s "$src" "$dest" && [[ $(stat -c %a "$src") == "$(stat -c %a "$dest")" ]]; then return; fi
        mkdir -p "$backup/$(dirname "$rel")"
        mv -- "$dest" "$backup/$rel"
    fi
    mkdir -p "$(dirname "$dest")"
    if [[ -d $src ]]; then ln -s "$src" "$dest"; else cp -p "$src" "$dest"; fi
}
deploy "$root/qtile" .config/qtile
while IFS= read -r -d '' file; do
    deploy "$file" "${file#home/}"
done < <(find home -type f -print0)
deploy profiles/nord-wave.png Pictures/nord-wave.png
if [[ $nitro == yes ]]; then
    deploy profiles/nitro/xinitrc .xinitrc
    deploy profiles/nitro/hdmi-hotplug-monitor.service .config/systemd/user/hdmi-hotplug-monitor.service
    systemctl --user daemon-reload
    systemctl --user enable hdmi-hotplug-monitor.service
fi
echo "Installed. Choose Qtile at the next X11 login. Keep the checkout at $root."
