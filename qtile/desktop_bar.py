import os
import subprocess
from pathlib import Path

from libqtile import bar, hook, qtile, widget
from libqtile.config import Screen
from libqtile.lazy import lazy
from libqtile.widget.tasklist import TaskList

from app_identity import app_identity
from desktop_commands import feedback, network_cmd, power_menu
from system_status import cpu_status, cpu_temperature_status, memory_status, weather_status

bar_font_size = 14
bar_foreground = "cdd6f4"


def sep():
    return widget.Sep(linewidth=1, padding=12, size_percent=45, foreground="404858")


def discord_background():
    for group in qtile.groups:
        for win in group.windows:
            if any(name.lower() == "discord" for name in (win.get_wm_class() or ())):
                return ""
    running = subprocess.run(["pgrep", "-u", str(os.getuid()), "-ix", "--quiet", "discord"])
    return "" if running.returncode == 0 else ""


def network_label():
    wireless = False
    for interface in Path("/sys/class/net").iterdir():
        if not (interface / "device").exists():
            continue
        try:
            if (interface / "operstate").read_text().strip() != "up":
                continue
        except OSError:
            continue
        if (interface / "wireless").exists() or (interface / "phy80211").exists():
            wireless = True
        elif interface.name.startswith(("en", "eth")):
            return "󰈀"
    return "󰖩" if wireless else "󰖪"


def metric(read, threshold):
    def poll():
        text = read()
        value = text.split()[-1].rstrip("%°C")
        if value.isdigit() and int(value) >= threshold:
            return f'<span foreground="#f38ba8">{text}</span>'
        return text
    return poll


widget_defaults = dict(
    font="Adwaita Sans", foreground=bar_foreground,
    fontsize=bar_font_size,
    padding=3,
)
extension_defaults = widget_defaults.copy()

class BatteryLevel(widget.Battery):

    def build_string(self, status):
        text = super().build_string(status)
        # Match the rounded percentage shown on the bar, even while charging.
        if self.layout is not None:
            low = round(status.percent * 100) <= round(self.low_percentage * 100)
            self.foreground = self.low_foreground if low else bar_foreground
            self.layout.colour = self.foreground
        return text


class LayoutIndicator(widget.CurrentLayout):
    def draw_icon(self):
        if self.mode != "icon":
            return super().draw_icon()
        if not self.icons_loaded:
            return
        icon = self.surfaces[self.current_layout]
        self.drawer.clear(self.background or self.bar.background)
        ctx = self.drawer.ctx
        ctx.save()
        ctx.translate((self.width - icon.width) / 2, (self.height - icon.height) / 2)
        self.drawer.set_source_rgb(self.foreground)
        ctx.mask(icon.pattern)
        ctx.restore()
        self.draw_at_default_position()


class OpenWindows(TaskList):
    """Show application windows across all five workspaces."""

    @property
    def windows(self):
        result = []
        for group in self.qtile.groups:
            for win in group.windows:
                if win.get_wm_type() not in ("normal", None):
                    continue
                if self.qtile.core.name == "x11":
                    states = win.window.get_property("_NET_WM_STATE", "ATOM", unpack=int)
                    if self.qtile.core.conn.atoms["_NET_WM_STATE_SKIP_TASKBAR"] in states:
                        continue
                elif win.skip_taskbar:
                    continue
                result.append(win)
        return result

    def get_taskname(self, window):
        prefix = "" if window.group is self.bar.screen.group else f"{window.group.name} · "
        if window.minimized:
            prefix += "− "
        icon, label = app_identity(window)
        return f"{prefix}{icon}  {label}"

    def select_window(self):
        win = self.clicked
        if not win or not win.group:
            return
        if win.group is not self.bar.screen.group:
            win.group.toscreen(self.bar.screen.index)
        if win.minimized:
            win.minimized = False
        win.group.focus(win, False)
        if win.floating:
            win.bring_to_front()

    def setup_hooks(self):
        super().setup_hooks()
        hook.subscribe.client_managed(self.update)
        hook.subscribe.client_killed(self.refresh_after_close)
        hook.subscribe.setgroup(self.update)

    def refresh_after_close(self, window):
        self.qtile.call_soon(self.update)


screens = [
    Screen(
        bottom=bar.Bar(
            [
                LayoutIndicator(name="currentlayout", mode="icon", scale=0.72, padding=8),
                widget.GroupBox(hide_unused=True, highlight_method="line", highlight_color="111318",
                                this_current_screen_border="89b4fa", active="cdd6f4",
                                inactive="7f849c", borderwidth=2, disable_drag=True),
                widget.Prompt(),
                OpenWindows(
                    icon_size=0, max_title_width=155, spacing=4, padding=4,
                    rounded=False, highlight_method="block", border="1e2430",
                    foreground=bar_foreground, urgent_border="80394b",
                ),
                widget.Chord(
                    chords_colors={"launch": ("#89b4fa", "#ffffff")},
                    name_transform=lambda name: name.upper(),
                ),
                widget.GenPollText(
                    name="discord_background", func=discord_background, update_interval=5,
                    font="Symbols Nerd Font", fontsize=17, foreground=bar_foreground,
                    mouse_callbacks={"Button1": lazy.spawn("discord")},
                ),
                sep(),
                widget.GenPollText(name="cpu_usage", func=metric(cpu_status, 80), update_interval=2),
                widget.GenPollText(name="ram_usage", func=metric(memory_status, 80), update_interval=5),
                widget.GenPollText(name="cpu_temp", func=metric(cpu_temperature_status, 85), update_interval=5),
                widget.DF(partition="/", format="󰋊 {uf:.0f}{m}", visible_on_warn=False,
                          warn_space=40, warn_color="f38ba8"),
                sep(),
                widget.GenPollText(name="weather", func=weather_status, update_interval=900, markup=False),
                widget.GenPollText(name="network", func=network_label, update_interval=5,
                                   mouse_callbacks={"Button1": lazy.spawn(network_cmd)}),
                widget.Volume(fmt="󰕾 {}", update_interval=0.5, mouse_callbacks={
                    "Button1": lazy.spawn(feedback("volume-mute")),
                    "Button4": lazy.spawn(feedback("volume-up")),
                    "Button5": lazy.spawn(feedback("volume-down")),
                }),
                *[
                    BatteryLevel(
                        name="battery", low_foreground="ff0000", update_interval=5,
                        battery=battery.name,
                        charge_char="󰂄",
                        discharge_char="󰁹",
                        full_char="󰁹",
                        not_charging_char="󰂃",
                        unknown_char="󰂑",
                        format="{char} {percent:2.0%}",
                        full_short_text="󰁹 100%",
                        show_short_text=False,
                        low_percentage=0.15,
                    )
                    for battery in sorted(Path("/sys/class/power_supply").glob("BAT*"))[:1]
                ],
                sep(),
                widget.Clock(format="%d %b  %H:%M"),
                widget.TextBox("", font="Symbols Nerd Font", fontsize=21, padding=12,
                               mouse_callbacks={"Button1": lazy.spawn(power_menu)}),
            ],
            28, background="111318",
        ),
    ),
]
