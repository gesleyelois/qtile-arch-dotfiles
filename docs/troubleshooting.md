# Testes e recuperação

Na raiz do clone, execute os comandos abaixo com as dependências do desktop instaladas.

```bash
qtile check -c qtile/config.py
./scripts/test-restore.sh
```

O teste cria um HOME temporário, instala os arquivos duas vezes sem usar pacman, verifica backups e executáveis e importa a configuração em um novo processo. O teste usa as dependências da máquina e não inicia o Xorg. A validação estática opcional depende de mypy e stubtest disponíveis no PATH.

Após um novo login, verifique a barra, Super + Esc, Print, áudio, Wi-Fi e o bloqueio. Consulte `~/.local/share/qtile/qtile.log` se algum widget falhar. Para verificar o bloqueio automático, use `pgrep -ax xss-lock` e `xset q`. Para o perfil Nitro, use `systemctl --user status hdmi-hotplug-monitor.service`.

Se o clima indicar N/A, confira a conectividade com wttr.in. Para ajustar o tema de notificações após instalar, use `dunstctl reload`.

## Restaurar arquivos substituídos

O instalador imprime a pasta criada em `~/.local/state/qtile-backup/install-*/`. Escolha a execução que contém os arquivos desejados. A segunda execução pode ter uma pasta vazia. A estrutura interna replica o diretório pessoal. Arquivos novos sem versão anterior não aparecem no backup.

Para voltar à configuração anterior do Qtile, informe a pasta correta em `backup` e preserve o link atual antes de restaurar. Se a versão anterior era outro link, mantenha também o clone de origem.

```bash
backup="$HOME/.local/state/qtile-backup/install-XXXXXXXX"
if test -e "$backup/.config/qtile" && test -L "$HOME/.config/qtile"; then
    mv "$HOME/.config/qtile" "$backup/qtile-link"
    cp -a "$backup/.config/qtile" "$HOME/.config/qtile"
fi
```

Para retirar o monitor do Nitro, use `systemctl --user disable --now hdmi-hotplug-monitor.service`. Restaure separadamente os demais arquivos necessários, preservando alterações posteriores. O backup do instalador é local e precisa ser copiado para fora do disco antes de uma formatação.
