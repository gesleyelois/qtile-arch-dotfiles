# Arch Linux · Qtile

Meu ambiente X11 com Max e Columns, barra inferior monocromática, cinco áreas de trabalho e 50 atalhos em inglês. Inclui Rofi, Alacritty, Dunst, Picom, Btop, Flameshot, nnn, bloqueio automático e o papel de parede Nord Wave.

## Restaurar em outra máquina

Parta de um Arch Linux atualizado com internet, usuário comum, sudo, Git e drivers de vídeo apropriados. Faça a instalação como o usuário que vai usar a sessão.

```bash
git clone https://github.com/gesleyelois/qtile-arch-dotfiles.git
cd qtile-arch-dotfiles
./scripts/install.sh --apps
```

Para instalar só o desktop, omita `--apps`. Para aplicar apenas os arquivos em uma máquina com os pacotes já instalados, use `--no-packages`. O instalador valida o Qtile antes de substituir os arquivos. Mantenha o clone no mesmo local, pois `~/.config/qtile` aponta para a pasta `qtile/` do repositório. Os demais arquivos são copiados. Uma nova execução preserva os arquivos substituídos em `~/.local/state/qtile-backup/install-*/`.

Escolha **Qtile** na tela de login. Se a máquina ainda não tiver um gerenciador de login e você quiser usar LightDM, instale e habilite um único gerenciador.

```bash
sudo pacman -S --needed lightdm lightdm-gtk-greeter
sudo systemctl enable lightdm.service
```

No próximo login, escolha a sessão Qtile. Confira a rede antes de reiniciar. O atalho de Wi-Fi usa NetworkManager com nmtui quando ativo, ou iwd com iwctl. O instalador preserva a configuração de rede existente. O volume espera um servidor compatível com PulseAudio e o perfil usa PipeWire.

## Restaurar no Acer Nitro AN515-57

Na mesma máquina, use este comando **no lugar** da instalação genérica, com o gerenciador systemd do usuário disponível.

```bash
./scripts/install.sh --apps --nitro
```

Esse perfil instala também o arquivo de startx e habilita o monitor HDMI para o próximo login. Pressupõe X11 em `:0`, Intel + NVIDIA, painel 1080p/144 Hz e TV acima do notebook. Confira saídas e áudio em [personalização](docs/customization.md). Para teclado brasileiro ABNT2 e rolagem natural, leia o [perfil de entrada](docs/input.md) antes de usar `./scripts/install-system-input.sh`. Esse script substitui arquivos de sistema e habilita Ctrl+Alt+Backspace para encerrar o X.

## Aplicativos

| Lista | O que restaura |
| --- | --- |
| [desktop](packages/desktop.txt) | Dependências e aplicativos essenciais, incluídos por padrão |
| [apps](packages/apps.txt) | Seleção opcional de 77 pacotes, incluindo Firefox, Chromium, Code OSS, Obsidian, LibreOffice e OBS |
| [native](packages/native.txt) | Inventário completo de 161 pacotes explícitos dos repositórios configurados, incluindo kernel, drivers e serviços |
| [foreign](packages/foreign.txt) | 30 pacotes externos, como Chrome, Cursor, Spotify e Insomnia |
| [snap](packages/snap.txt) | IntelliJ IDEA Ultimate e Postman |
| [npm](packages/npm.txt) | Ferramentas globais, incluindo Codex, Gemini CLI e pnpm |

O comando abaixo exibe a lista antes da instalação. Substitua `foreign` por `apps`, `native`, `snap` ou `npm` para revisar cada grupo.

```bash
./scripts/restore-apps.sh foreign
# Depois de revisar a lista e instalar o yay
./scripts/restore-apps.sh foreign --install
```

Revise os pacotes externos e seus PKGBUILDs. Alguns podem ter sido instalados localmente, mudado de nome ou saído do AUR. O grupo `native` inclui drivers de várias GPUs e dois gerenciadores de login. Edite a lista para a máquina de destino antes de instalar. A instalação de pacotes não habilita serviços automaticamente pelo script. As listas guardam nomes, sem congelar versões ou dependências.

Para Snap, configure snapd antes de usar o perfil. IntelliJ usa confinamento clássico. Para npm, instale Node.js e npm e inclua `$HOME/.local/bin` no PATH. Veja também [ferramentas instaladas fora dos gerenciadores](docs/customization.md).

## Verificação e recuperação

- [Atalhos e comportamento do desktop](docs/qtile.md)
- [Ajustes de hardware, rede e aplicativos](docs/customization.md)
- [Testes e recuperação de backups](docs/troubleshooting.md)

Antes de formatar, faça backup separado de documentos, projetos, chaves, credenciais, bancos de dados e perfis de aplicativos. Este repositório público guarda configurações selecionadas e listas de programas. O papel de parede em `profiles/nord-wave.png` mantém os metadados de autoria do arquivo original.
