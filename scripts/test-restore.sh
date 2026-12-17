#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."
export HOME
HOME=$(mktemp -d)
trap 'rm -rf -- "$HOME"' EXIT
export XDG_CONFIG_HOME="$HOME/.config" XDG_STATE_HOME="$HOME/.local/state" XDG_CACHE_HOME="$HOME/.cache"
export PATH=/usr/bin:/bin
mkdir -p "$HOME/.config/qtile" "$HOME/.config/dunst"
echo previous > "$HOME/.config/qtile/config.py"
echo previous > "$HOME/.config/dunst/dunstrc"
for pass in 1 2; do
    scripts/install.sh --no-packages
    test -L "$HOME/.config/qtile"
    test -x "$HOME/.local/bin/nnn"
    test -x "$HOME/.local/bin/flameshot"
    test -s "$HOME/Pictures/nord-wave.png"
    while IFS= read -r -d '' file; do
        cmp "$file" "$HOME/${file#home/}"
    done < <(find home -type f -print0)
done
grep -qx previous "$HOME"/.local/state/qtile-backup/install-*/.config/qtile/config.py
grep -qx previous "$HOME"/.local/state/qtile-backup/install-*/.config/dunst/dunstrc
cd "$HOME/.config/qtile"
python - <<'PY'
import os, shutil, shlex
import config
from desktop_keys import shortcut_rows
from pathlib import Path
assert len(config.keys) == len({(tuple(sorted(k.modifiers)), k.key) for k in config.keys})
assert len(shortcut_rows()) == len(config.keys)
for key in config.keys:
    assert key.desc
    for call in key.commands:
        if call.name == "spawn":
            args = call.args[0]
            if isinstance(args, str):
                args = shlex.split(args)
            assert shutil.which(args[0]), args
            if "-e" in args:
                assert shutil.which(args[args.index("-e")+1]), args
        if call.selectors and call.selectors[0][0] == "layout":
            for layout in config.layouts:
                if not call._layouts or layout.name in call._layouts:
                    assert call.name in layout.commands(), call.name
for file in Path(".").glob("*.sh"):
    assert os.access(file, os.X_OK), file
print(len(config.keys), "shortcuts verified")
PY
