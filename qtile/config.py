import os
import subprocess

from libqtile import hook, layout
from libqtile.config import Match

from desktop_bar import extension_defaults, screens, widget_defaults
from desktop_keys import groups, keys, mod, mouse, terminal

layouts = [
    layout.Max(),
    layout.Columns(border_focus="#89b4fa", border_normal="#1e2430",
                   border_width=1, margin=3, margin_on_single=0),
]

dgroups_key_binder = None
dgroups_app_rules: list = []
follow_mouse_focus = True
bring_front_click = False
floats_kept_above = True
cursor_warp = False

floating_layout = layout.Floating(
    float_rules=[
        *layout.Floating.default_float_rules,
        Match(wm_class="confirmreset"),
        Match(wm_class="makebranch"),
        Match(wm_class="maketag"),
        Match(wm_class="ssh-askpass"),
        Match(title="branchdialog"),
        Match(title="pinentry"),
    ]
)

auto_fullscreen = True
focus_on_window_activation = "smart"
reconfigure_screens = True
auto_minimize = True


@hook.subscribe.startup_once
def autostart():
    script = os.path.expanduser("~/.config/qtile/autostart.sh")
    subprocess.Popen(["sh", script])


wmname = "LG3D"
