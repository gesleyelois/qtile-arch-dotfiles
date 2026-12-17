# Personalização

- `qtile/config.py` define layouts e inicialização. `desktop_keys.py` centraliza atalhos, grupos e mouse.
- `desktop_bar.py` controla cores, fontes, bateria e lista de janelas. `app_identity.py` associa classes a nomes e símbolos. Use `xprop WM_CLASS` e clique em uma janela para obter sua classe.
- `system_status.py` lê CPU, memória, temperatura e clima. Para desativar o acesso ao wttr.in, remova o widget weather de `desktop_bar.py`.
- `desktop_commands.py`, `desktop-feedback.sh` e `wifi-menu.sh` controlam os comandos externos. Verifique o volume, o brilho e o microfone com as teclas do próprio teclado.
- `home/` contém cópias das configurações dos aplicativos e scripts locais. Faça alterações permanentes no clone e execute novamente o instalador. O Flameshot usa a pasta de captura padrão do usuário.
- A imagem instalada em `~/Pictures/nord-wave.png` tem prioridade. O caminho alternativo é `~/Pictures/Imagens/Diversos/nord-wave.png`.

## Hardware

A barra procura a primeira bateria BAT* presente e omite o indicador em desktops sem bateria. A conexão Wi-Fi é detectada por sysfs. Configure previamente o gerenciador de rede e a obtenção de endereço IP. Evite habilitar dois gerenciadores para a mesma interface.

O perfil Nitro é opcional. Confira `xrandr --listproviders`, `xrandr --query` e `pactl list short sinks`. Edite `qtile/setup-displays.sh` para a geometria e `qtile/handle-hdmi-hotplug.sh` para os identificadores PCI de áudio. O serviço em `profiles/nitro/` pressupõe DISPLAY=:0 e ~/.Xauthority. O monitor de HDMI roda após login e pode reiniciar o Qtile ao conectar a TV.

## Ferramentas adicionais

No computador de origem também havia ferramentas fora dos perfis principais. Confira Helm, Claude Code, uv, pipx e aider-chat. Reinstale as que usa a partir das fontes originais. Para o Aider, escolha um gerenciador, por exemplo `pipx install aider-chat`. O Codex também aparece no perfil npm. Evite duplicar a instalação com uma versão independente no PATH.

Perfis de navegador, contas de chat, extensões, sessões, chaves SSH, senhas Wi-Fi e ambientes de projetos devem ser migrados de forma privada.

## Perfis opcionais da instalação original

O perfil de rede em `profiles/networkd/` usa DHCP com prioridade para Ethernet. Para reproduzi-lo em uma instalação nova que já tenha iwd e systemd-networkd como gerenciadores, confira os nomes das interfaces e copie os arquivos antes de iniciar os serviços. Verifique também a configuração de DNS. Não execute esses passos em uma sessão remota que dependa da conexão atual.

```bash
sudo install -Dm644 -t /etc/systemd/network profiles/networkd/*.network
sudo systemctl enable iwd.service systemd-networkd.service
```

A máquina de origem usa LightDM Mini Greeter. Para reproduzir a tela de login, instale primeiro lightdm e lightdm-mini-greeter. Confira se a sessão Qtile e o greeter existem em /usr/share/xsessions e /usr/share/xgreeters. Após preservar configurações anteriores, execute como o usuário que fará login.

```bash
sed "s/@LOGIN@/$(id -un)/" profiles/lightdm/lightdm-mini-greeter.conf.in |
    sudo tee /etc/lightdm/lightdm-mini-greeter.conf >/dev/null
sudo install -Dm644 profiles/lightdm/60-qtile.conf /etc/lightdm/lightdm.conf.d/60-qtile.conf
sudo lightdm --show-config
```

Verifique se lightdm.conf não sobrescreve o greeter ou a sessão antes de habilitar o LightDM. Este perfil mostra apenas o usuário configurado. Mantenha o GTK Greeter em máquinas compartilhadas.
