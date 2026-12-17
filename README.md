# Dotfiles do Qtile para Arch Linux

Configurações e scripts para restaurar meu ambiente **Qtile no X11** depois de formatar o Acer Nitro ou migrar para outro computador com Arch Linux.

O desktop usa Max e Columns, cinco áreas de trabalho e uma barra inferior monocromática. Inclui Rofi, Alacritty, Dunst, Picom, Btop, Flameshot, nnn, bloqueio automático e o [papel de parede Nord Wave](profiles/nord-wave.png).

[Atalhos](docs/qtile.md) · [Personalização](docs/customization.md) · [Teclado e touchpad](docs/input.md) · [Recuperação](docs/troubleshooting.md)

> **Antes de formatar**, copie para outro disco seus projetos, documentos, chaves, credenciais, bancos de dados e perfis de aplicativos. Confira também se há alterações locais no clone com `git status`. Só os arquivos publicados no GitHub estarão disponíveis ao clonar de novo.

## 1. Preparar a instalação

Comece com o Arch Linux instalado e atualizado, acesso à internet, Git, sudo e os drivers de vídeo adequados. Execute os scripts com o usuário que vai usar o desktop, sem colocar `sudo` antes do instalador.

Escolha uma pasta permanente para o clone. O instalador cria um link de `~/.config/qtile` para a pasta [qtile/](qtile/) do repositório. Mover ou apagar o clone quebra esse link.

```bash
git clone https://github.com/gesleyelois/qtile-arch-dotfiles.git
cd qtile-arch-dotfiles
```

## 2. Escolher um perfil

Execute **uma** das opções abaixo, na raiz do clone.

| Objetivo | Comando |
| --- | --- |
| Restaurar o Acer Nitro AN515-57 com os aplicativos e o perfil HDMI | `./scripts/install.sh --apps --nitro` |
| Instalar o desktop e os aplicativos em outra máquina | `./scripts/install.sh --apps` |
| Instalar apenas o desktop e suas dependências | `./scripts/install.sh` |
| Reaplicar os arquivos com as dependências já instaladas | `./scripts/install.sh --no-packages` |

**Perfil Nitro.** A opção `--nitro` instala `~/.xinitrc` e habilita o monitor HDMI para o próximo login. Requer o systemd do usuário ativo e pressupõe X11 em `:0`, Intel + NVIDIA, painel 1080p a 144 Hz e TV acima do notebook. Confira [saídas de vídeo e áudio](docs/customization.md#hardware) antes de usá-la.

O instalador valida o Qtile, copia os arquivos de [home/](home/) e instala o wallpaper. Antes de substituir configurações diferentes, guarda as versões anteriores em `~/.local/state/qtile-backup/install-*/`. Esse backup fica no próprio disco.

## 3. Entrar no Qtile

Se já usa um gerenciador de login, escolha **Qtile** na próxima entrada. Se ainda não tem um e quer usar o LightDM, instale e habilite o serviço com os comandos abaixo.

```bash
sudo pacman -S --needed lightdm lightdm-gtk-greeter
sudo systemctl enable lightdm.service
```

Antes de reiniciar, confira a rede. O instalador preserva a configuração existente. **Super + I** abre o nmtui quando o NetworkManager está ativo e disponível, ou o iwctl com iwd. Os [perfis opcionais de rede e login](docs/customization.md) documentam o uso de systemd-networkd e LightDM Mini Greeter na máquina original.

Para ABNT2, toque para clicar e rolagem natural, consulte o [perfil de entrada](docs/input.md). O script correspondente substitui arquivos de sistema e habilita Ctrl + Alt + Backspace para encerrar o X.

## 4. Restaurar os demais aplicativos

A opção `--apps` instala apenas as duas primeiras listas. Os demais grupos são independentes e podem incluir pacotes já presentes no desktop.

| Lista | Conteúdo |
| --- | --- |
| [desktop](packages/desktop.txt) | Qtile, utilitários, fontes, áudio PipeWire e dependências da sessão |
| [apps](packages/apps.txt) | Firefox, Chromium, Code OSS, Obsidian, LibreOffice, OBS e outras ferramentas |
| [native](packages/native.txt) | Inventário do pacman com kernel, drivers, serviços e dois gerenciadores de login |
| [foreign](packages/foreign.txt) | Pacotes externos, incluindo Chrome, Cursor, Spotify e Insomnia |
| [snap](packages/snap.txt) | IntelliJ IDEA Ultimate e Postman |
| [npm](packages/npm.txt) | Ferramentas globais, incluindo Codex, Gemini CLI e pnpm |

Para consultar um grupo sem instalar nada, use o nome da lista. Por exemplo, para revisar os pacotes externos, execute

```bash
./scripts/restore-apps.sh foreign
```

Depois de revisar a lista e os PKGBUILDs e instalar o yay, execute

```bash
./scripts/restore-apps.sh foreign --install
```

- **native** — adapte a lista ao hardware antes de instalar. Ela inclui drivers de várias GPUs. O script não habilita os serviços dessa lista.
- **foreign** — alguns pacotes podem ter sido instalados localmente, mudado de nome ou saído do AUR.
- **snap** — configure o snapd primeiro. O IntelliJ usa confinamento clássico.
- **npm** — instale Node.js e npm e inclua `$HOME/.local/bin` no PATH.

As listas registram nomes de pacotes, sem fixar versões. Consulte também as [ferramentas instaladas separadamente](docs/customization.md#ferramentas-adicionais).

## 5. Verificar a restauração

Com as dependências instaladas, valide a configuração e teste a instalação em um diretório pessoal temporário.

```bash
qtile check -c qtile/config.py
./scripts/test-restore.sh
```

O teste executa o instalador duas vezes, verifica os backups e confere os atalhos. Ele usa os pacotes da máquina e não inicia uma sessão gráfica.

Após reiniciar e entrar no Qtile, confira a barra, abra os atalhos com **Super + Esc** e teste **Print** e **Super + I**. No Nitro, confira também o HDMI. Se precisar desfazer uma alteração, siga o [guia de recuperação](docs/troubleshooting.md).
