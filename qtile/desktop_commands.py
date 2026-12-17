import os

network_cmd = ["alacritty", "-T", "Wi-Fi", "-e",
               os.path.expanduser("~/.config/qtile/wifi-menu.sh")]
files_cmd = ["alacritty", "-T", "Arquivos", "-e",
             os.path.expanduser("~/.local/bin/nnn"), os.path.expanduser("~")]

def feedback(action):
    return [os.path.expanduser("~/.config/qtile/desktop-feedback.sh"), action]


power_menu = os.path.expanduser("~/.config/qtile/power-menu.sh")
