import os
import subprocess

from libqtile.config import Click, Drag, Group, Key
from libqtile.lazy import lazy
from libqtile.utils import guess_terminal

from desktop_commands import (
    files_cmd, network_cmd, power_menu, feedback,
)

mod = "mod4"
terminal = guess_terminal() or "alacritty"


KEY_LABELS = {
    "mod4": "Super", "shift": "Shift", "control": "Ctrl",
    "Return": "Enter", "space": "Space", "Escape": "Esc",
    "Left": "←", "Right": "→", "Down": "↓", "Up": "↑",
    "XF86MonBrightnessDown": "Brightness ↓",
    "XF86MonBrightnessUp": "Brightness ↑",
    "XF86AudioRaiseVolume": "Volume ↑",
    "XF86AudioLowerVolume": "Volume ↓",
    "XF86AudioMute": "Fn + F8",
    "XF86AudioMicMute": "Fn + F7",
}


def shortcut_rows():
    entries = []
    for key in keys:
        combo = " + ".join(
            KEY_LABELS.get(k, k.upper() if len(k) == 1 else k)
            for k in [*key.modifiers, key.key]
        )
        entries.append((combo, key.desc))
    width = max(len(combo) for combo, _ in entries)
    return [f"{combo:<{width}}  │  {desc}" for combo, desc in entries]


def show_keys(qtile):
    rows = shortcut_rows()
    theme = 'window { width: 740px; } element-text { font: "Adwaita Mono 11"; }'
    menu = subprocess.Popen(["rofi", "-dmenu", "-p", "Keyboard shortcuts", "-theme-str", theme], stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, text=True)
    menu.stdin.write("\n".join(rows))
    menu.stdin.close()


keys = [
    Key([mod, "shift"], "l", lazy.spawn("i3lock --color=0f1115"), desc="Lock screen"),
    Key([mod], "b", lazy.hide_show_bar("bottom"), desc="Toggle bottom bar"),
    Key([mod], "e", lazy.spawn(files_cmd), desc="Open file manager"),
    Key([mod], "p", lazy.spawn(power_menu), desc="Open power menu"),
    Key([mod], "m", lazy.spawn("alacritty -e btop"), desc="Open system monitor"),
    Key([mod], "d", lazy.spawn(feedback("notifications")), desc="Toggle notifications"),
    Key([mod], "Escape", lazy.function(show_keys), desc="Show keyboard shortcuts"),
    Key([mod], "a", lazy.spawn("rofi -show window"), desc="Switch windows"),
    Key([mod], "i", lazy.spawn(network_cmd), desc="Manage Wi-Fi"),
    Key([mod], "Left", lazy.layout.left().when(layout="columns"),
        lazy.layout.previous().when(layout="max"), desc="Focus left or previous window"),
    Key([mod], "Right", lazy.layout.right().when(layout="columns"),
        lazy.layout.next().when(layout="max"), desc="Focus right or next window"),
    Key([mod], "Down", lazy.layout.down(), desc="Focus down or next window"),
    Key([mod], "Up", lazy.layout.up(), desc="Focus up or previous window"),
    Key([mod], "Tab", lazy.layout.next(), desc="Focus next window"),
    Key([mod, "shift"], "Left", lazy.layout.shuffle_left().when(layout="columns", when_floating=False),
        desc="Columns · Move window left"),
    Key([mod, "control"], "h", lazy.layout.grow_left().when(layout="columns", when_floating=False),
        desc="Columns · Grow window left"),
    Key([mod, "shift"], "Right", lazy.layout.shuffle_right().when(layout="columns", when_floating=False),
        desc="Columns · Move window right"),
    Key([mod, "control"], "l", lazy.layout.grow_right().when(layout="columns", when_floating=False),
        desc="Columns · Grow window right"),
    Key([mod, "shift"], "Down", lazy.layout.shuffle_down().when(layout="columns", when_floating=False),
        desc="Columns · Move window down"),
    Key([mod, "control"], "j", lazy.layout.grow_down().when(layout="columns", when_floating=False),
        desc="Columns · Grow window down"),
    Key([mod, "shift"], "Up", lazy.layout.shuffle_up().when(layout="columns", when_floating=False),
        desc="Columns · Move window up"),
    Key([mod, "control"], "k", lazy.layout.grow_up().when(layout="columns", when_floating=False),
        desc="Columns · Grow window up"),
    Key([mod], "n", lazy.layout.normalize().when(layout="columns"), desc="Columns · Equalize sizes"),
    Key([mod, "shift"], "Return", lazy.layout.toggle_split().when(layout="columns"),
        desc="Columns · Toggle column split"),
    Key([mod], "Return", lazy.spawn(terminal), desc="Open terminal"),
    Key([mod, "control"], "t", lazy.next_layout(), desc="Switch layout"),
    Key([mod], "w", lazy.window.kill(), desc="Close focused window"),
    Key([mod], "f", lazy.window.toggle_fullscreen(), desc="Toggle fullscreen"),
    Key([mod], "t", lazy.window.toggle_floating(), desc="Toggle floating mode"),
    Key([mod, "control"], "r", lazy.reload_config(), desc="Reload Qtile configuration"),
    Key([mod, "control"], "q", lazy.shutdown(), desc="Exit Qtile"),
    Key([mod], "r", lazy.spawncmd(), desc="Run command"),
    Key([mod], "space", lazy.spawn("rofi -show drun"), desc="Open app launcher"),
    Key([], "Print", lazy.spawn([os.path.expanduser("~/.local/bin/flameshot"), "gui"]), desc="Capture screen region"),
    Key([], "XF86MonBrightnessDown", lazy.spawn(feedback("brightness-down")), desc="Decrease brightness"),
    Key([], "XF86MonBrightnessUp", lazy.spawn(feedback("brightness-up")), desc="Increase brightness"),
    Key([], "XF86AudioRaiseVolume", lazy.spawn(feedback("volume-up")), desc="Increase volume"),
    Key([], "XF86AudioLowerVolume", lazy.spawn(feedback("volume-down")), desc="Decrease volume"),
    Key([], "XF86AudioMute", lazy.spawn(feedback("volume-mute")), desc="Toggle speaker mute"),
    Key([], "XF86AudioMicMute", lazy.spawn(feedback("microphone")),
        desc="Toggle microphone mute"),
]

groups = [Group(i) for i in "12345"]
for group in groups:
    keys.extend(
        [
            Key([mod], group.name, lazy.group[group.name].toscreen(), desc=f"Switch to group {group.name}"),
            Key([mod, "shift"], group.name, lazy.window.togroup(group.name, switch_group=True), desc=f"Move window to group {group.name}"),
        ]
    )

mouse = [
    Drag([mod], "Button1", lazy.window.set_position_floating(), start=lazy.window.get_position()),
    Drag([mod], "Button3", lazy.window.set_size_floating(), start=lazy.window.get_size()),
    Click([mod], "Button2", lazy.window.bring_to_front()),
]
