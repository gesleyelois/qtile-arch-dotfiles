from collections.abc import Iterable

APP_RULES: tuple[tuple[tuple[str, ...], str, str], ...] = (
    (("warp",), "", "Warp"),
    (("alacritty", "kitty", "wezterm", "terminal"), "", "Terminal"),
    (("firefox",), "", "Firefox"),
    (("vivaldi",), "", "Vivaldi"),
    (("brave",), "", "Brave"),
    (("chromium",), "", "Chromium"),
    (("chrome",), "", "Chrome"),
    (("chatgpt", "codex"), "", "ChatGPT"),
    (("code-oss",), "", "Code OSS"),
    (("visual studio code", "code"), "", "VS Code"),
    (("cursor",), "", "Cursor"),
    (("intellij", "idea"), "", "IntelliJ"),
    (("pycharm",), "", "PyCharm"),
    (("webstorm",), "", "WebStorm"),
    (("jetbrains",), "", "JetBrains"),
    (("discord",), "", "Discord"),
    (("slack",), "", "Slack"),
    (("spotify",), "", "Spotify"),
    (("obsidian",), "󰠮", "Obsidian"),
    (("postman",), "󰛮", "Postman"),
    (("insomnia",), "󰛮", "Insomnia"),
    (("thunar",), "", "Thunar"),
    (("nautilus",), "", "Files"),
    (("dolphin",), "", "Dolphin"),
    (("file",), "", "Files"),
)

DEFAULT_APP_ICON = "󰣆"
DEFAULT_APP_LABEL = "App"

def _as_text_list(value) -> list[str]:
    if value is None:
        return []
    if isinstance(value, str):
        return [value]
    if isinstance(value, Iterable):
        return [str(item) for item in value if item]
    return [str(value)]


def _window_terms(window) -> list[str]:
    terms: list[str] = []

    for method_name in ("get_wm_class", "get_wm_window_role"):
        method = getattr(window, method_name, None)
        if callable(method):
            try:
                terms.extend(_as_text_list(method()))
            except Exception:
                pass

    for attr_name in ("wm_class", "window_class", "name", "title"):
        terms.extend(_as_text_list(getattr(window, attr_name, None)))

    return [term.lower() for term in terms if term]


def _window_classes(window) -> list[str]:
    terms: list[str] = []

    method = getattr(window, "get_wm_class", None)
    if callable(method):
        try:
            terms.extend(_as_text_list(method()))
        except Exception:
            pass

    for attr_name in ("wm_class", "window_class"):
        terms.extend(_as_text_list(getattr(window, attr_name, None)))

    return [term for term in terms if term]


def _fallback_label(window) -> str:
    terms = _window_classes(window) or _as_text_list(getattr(window, "name", None))
    if not terms:
        return DEFAULT_APP_LABEL

    label = terms[0].replace("-", " ").replace("_", " ").strip()
    return label.title() if label else DEFAULT_APP_LABEL


def app_identity(window) -> tuple[str, str]:
    # Prefer WM_CLASS over application names mentioned in a tab or document title.
    classes = [name.lower() for name in _window_classes(window)]
    for terms in (classes, _window_terms(window)):
        for patterns, icon, label in APP_RULES:
            if any(pattern in term for pattern in patterns for term in terms):
                return icon, label
    return DEFAULT_APP_ICON, _fallback_label(window)
