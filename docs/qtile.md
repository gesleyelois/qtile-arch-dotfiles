# Sessão do Qtile

Use **Super + Esc** para pesquisar a lista completa, gerada a partir dos atalhos ativos. Super é a tecla Windows.

| Atalho | Ação |
| --- | --- |
| Super + Enter / Espaço | Abrir terminal / Rofi |
| Super + E / I / M | Abrir nnn / Wi-Fi / Btop |
| Super + A / Tab | Selecionar uma janela / próxima janela |
| Super + Ctrl + T | Alternar Max e Columns |
| Super + setas | Mudar foco |
| Super + Shift + setas | Mover janela no Columns |
| Super + Ctrl + H/J/K/L | Redimensionar no Columns |
| Super + N / Super + Shift + Enter | Equalizar / alternar divisão da coluna |
| Super + 1–5 | Trocar de área de trabalho |
| Super + Shift + 1–5 | Levar janela para a área indicada |
| Super + B / D | Alternar barra / notificações |
| Super + Shift + L | Bloquear com i3lock |
| Super + P | Menu de energia com confirmação |
| Print | Capturar uma região |
| Super + Ctrl + R | Recarregar a configuração |

Os rótulos Fn + F7 e Fn + F8 correspondem ao Nitro. Os comandos usam os eventos XF86 de microfone e áudio. As teclas F normais ficam disponíveis aos aplicativos.

A barra lista janelas de todas as áreas. Clique para mudar o foco. Quando o Discord roda sem janela, o ícone aparece antes dos indicadores de consumo. O Flameshot roda sem ícone. CPU, memória, temperatura, espaço livre, clima, rede, áudio e relógio permanecem visíveis. A bateria fica vermelha até 15%, inclusive ao carregar.

O login inicia o Picom sem monitor externo, aplica o wallpaper, inicia o Flameshot e configura o xss-lock com 10 minutos de inatividade e bloqueio antes da suspensão. O Dunst atende notificações via D-Bus. A consulta ao wttr.in usa o endereço IP para estimar a localização e retorna apenas a temperatura.
