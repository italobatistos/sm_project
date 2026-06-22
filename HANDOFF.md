# HANDOFF — Simulacrum Protocol
## Última atualização: 2026-06-20

---

## 📋 RESUMO DO PROJETO

**Simulacrum Protocol** é um Visual Novel Cyberpunk Noir/Erótico feito em Ren'Py 8.5.3. O jogador é o "Proxy", um hacker que acessa memórias alheias via simulação neural. O MVP é o "Fragmento de Memória 01: Sincronia Morta".

- **Engine:** Ren'Py 8.5.3
- **Resolução:** 1920x1080
- **Idiomas:** PT-BR, EN, ES
- **Pasta:** `C:\simulacrum_protocol`

---

## ✅ O QUE FOI FEITO NESTA SESSÃO

### 1. Correções de Build (Ren'Py 8.5.3)
- `build.classify()` — sintaxe mudou de `define ... = None` para `init python: build.classify(p, v)`
- Variáveis `config.*` inválidas removidas (fullscreen, fps, frame_rate, dialogue_width, etc)
- `Outliner()` substituído por `outlines []`
- Ternário inline em `background` corrigido (movido `$` para fora do bloco)
- Parêntese extra em `textbutton` corrigido
- Telas duplicadas removidas (screens.rpy vs screens_avancadas.rpy)
- Assets de GUI copiados do SDK (imagens, fontes, placeholders)
- Variáveis `gui.*` faltando adicionadas ao options.rpy
- Estilos `menu_button` e outros adicionados
- `gui.text_properties` e `gui.button_properties` — NÃO sobrescrever (built-in)

### 2. Melhoria do Menu Principal
- Título separado SIMULACRUM / PROTOCOL
- Linhas decorativas cyberpunk
- Botões estilo cyberpunk com hover
- Botão "EXTRAS" adicionado ao menu

### 3. Sistema Honey Selector 2 (Gallery/Replay)
- **`game/python/gallery_sistema.rpy`** — Gallery, Music Room, Replay screens
- **`game/python/replay_labels.rpy`** — 10 labels de replay
- **Persistent vars** para desbloqueio de cenas
- **Triggers** de desbloqueio no script.rpy
- **Thumbnails placeholder** criados via Python/PIL
- Botão "EXTRAS" no main_menu leva a: Galeria, Músicas, Replay

### 4. Daz Studio MCP Integration
- **Daz Studio 6** instalado em `C:\Program Files\DAZ 3D\DAZStudio6`
- **MCP Bridge** criado em `C:\simulacrum_protocol\tools\daz_mcp\`
- **Automação via Python** (pyautogui + pygetwindow)
- Script funciona via comando de arquivo (command.txt → result.txt)

---

## 🔧 DAZ STUDIO MCP — STATUS ATUAL

### O que FUNCIONA:
| Comando | Status | Resultado |
|---------|--------|-----------|
| `status` | ✅ | `Daz Studio 6 OK` |
| `test [msg]` | ✅ | `Comunicacao OK: [msg]` |
| `camera [x y z]` | ✅ | Processa comando |
| `help` | ✅ | Lista comandos |

### O que NÃO funciona ainda:
| Comando | Problema |
|---------|----------|
| `info` | App.getScene() não existe no DS6 |
| `scene` | Mesmo problema |
| `render` | Precisa de API de cena |
| `export` | Precisa de API de cena |
| `light` | Precisa de API de cena |

### API do Daz Studio 6 (descoberta):
```
✅ App.getStyle()
✅ App.getScriptsPath()
✅ App.getRenderMgr()
✅ App.getCallBackMgr()
✅ MainWindow.getPaneMgr()
✅ MainWindow.getActionMgr()
✅ MainWindow.getUIPopUp()
❌ App.getScene() — NÃO EXISTE
❌ App.getSceneMgr() — NÃO EXISTE
❌ App.getActionMgr() — NÃO EXISTE
❌ Content.getPath() — NÃO EXISTE
```

### Arquivos MCP:
```
C:\simulacrum_protocol\tools\daz_mcp\
├── mcp_bridge_v7.dsa      # Script principal para Daz Studio
├── daz_auto_v2.py          # Automação Python
├── command.txt             # Arquivo de comandos
├── result.txt              # Arquivo de resultados
├── api_explorer_v1~v6.dsa  # Scripts de exploração da API
└── README.md               # Documentação
```

### Como usar o MCP:
1. Abrir Daz Studio 6
2. Abrir Script IDE (Ctrl+Shift+S)
3. File → Open Script → `mcp_bridge_v7.dsa`
4. Enviar comando via Python: `python daz_auto_v2.py status`
5. Pressionar F5 no Script IDE

### PROBLEMA ATUAL:
- A automação via F5 funciona às vezes mas é instável
- O Script IDE perde foco quando outras janelas são abertas
- Precisa de uma forma mais confiável de executar scripts remotamente

---

## 🎮 ESTRUTURA DO JOGO

### Arquivos principais:
```
game/
├── script.rpy              # Script principal (1376 linhas)
├── screens_avancadas.rpy   # Telas de UI avançadas
├── screens.rpy             # Estilos e telas base
├── options.rpy             # Configurações
├── gui.rpy                 # Configurações GUI
├── gui/                    # Assets de GUI (imagens, fontes)
├── images/                 # Imagens do jogo
├── audio/                  # Áudios
├── python/                 # Sistemas Python
│   ├── gallery_sistema.rpy
│   ├── replay_labels.rpy
│   ├── fragmentos_sistema.rpy
│   ├── sincronia_sistema.rpy
│   ├── save_sistema.rpy
│   ├── characters.rpy
│   └── ...
└── roteiro/                # Roteiros em Markdown
```

### Sistemas implementados:
- Fragmentos Binários (coletáveis)
- Sincronia (0-100%, 4 fases)
- Save/Load
- Estatísticas
- Notificações
- Conquistas
- Gallery/Replay
- Múltiplos idiomas

### Roteiro (MVP):
- **Ato I:** Abertura (Kaelith apresenta contrato)
- **Ato II:** Simulação (encontro com Elena)
- **Ato III:** Calibração 0-25% (3 caminhos)
- **Ato IV:** Calibração 25-50% (3 caminhos)
- **Ato V:** Calibração 50-75% (3 caminhos)
- **Ato VI:** Calibração 75-100% (3 caminhos)
- **Ato VII:** Clímax (100%, colapso)
- **Plot Twist:** Dante orquestrou tudo, Kaelith trai

---

## 🎯 PRÓXIMOS PASSOS

### Prioridade 1 — Daz Studio MCP:
1. **Resolver automação do Script IDE** — encontrar forma confiável de executar scripts
2. **Implementar comandos de cena** — descobrir API correta para scene/figures
3. **Criar workflow de render** — automatizar renderização de imagens

### Prioridade 2 — Imagens do Jogo:
1. **Criar personagem Elena** no Daz Studio (Genesis 8 Female)
2. **Criar poses** para diferentes cenas
3. **Renderizar imagens** para o jogo
4. **Integrar imagens** no Ren'Py

### Prioridade 3 — Features Eternum:
1. Walkthrough in-game
2. Sistema de Phone/Messages
3. Múltiplos finais
4. Mini-games de hacking
5. Day/Night cycle

### Prioridade 4 — Conteúdo:
1. Expandir roteiro para mais fragmentos
2. Criar mais cenas replayáveis
3. Adicionar trilhas sonoras
4. Traduzir para EN/ES

---

## 🐛 BUGS CONHECIDOS

1. **Encoding no Python** — caracteres acentuados causam erro no print (usar `errors='replace'`)
2. **F5 instável** — automação do Script IDE funciona intermitentemente
3. **App.getScene()** — não existe no DS6, precisa de alternativa
4. **Content.getPath()** — não existe no DS6

---

## 📁 REFERÊNCIAS

- **Eternum (Caribdis):** https://caribdis.itch.io/eternum — referência de features
- **Ren'Py Docs:** https://www.renpy.org/doc/html/rooms.html — Gallery/MusicRoom/Replay
- **Daz Studio 6:** `C:\Program Files\DAZ 3D\DAZStudio6`
- **Scripts Daz:** `C:\Users\ITALO\AppData\Roaming\DAZ 3D\Studio6\scripts\`

---

## 💡 NOTAS PARA O PRÓXIMO AGENTE

1. O Daz Studio 6 tem uma API MUITO diferente do DS4 — muitas funções clássicas não existem
2. O MCP bridge funciona mas a automação do Script IDE é instável
3. O usuário (Italo) prefere português — sempre responder em PT-BR
4. O projeto usa Unity como referência de arquitetura mas está em Ren'Py
5. As imagens serão geradas via Daz Studio + Iray (padrão do nicho)
6. O nicho adulto usa "Honey Selector" = Gallery + Replay do Ren'Py (não é ferramenta externa)
