# Simulacrum Protocol

Jogo de Visual Novel — Techno-Thriller Erótico / Cyberpunk Noir

## Estrutura do Projeto

```
simulacrum_protocol/
├── game/
│   ├── script.rpy          # Script principal do jogo
│   ├── screens.rpy         # Telas e interfaces
│   ├── options.rpy         # Configurações do jogo
│   ├── gui.rpy             # Configurações da interface
│   ├── images/
│   │   ├── characters/     # Renders dos personagens
│   │   ├── scenes/         # Cenas e backgrounds
│   │   ├── ui/             # Elementos de interface
│   │   ├── glitches/       # Assets de glitch art
│   │   └── backgrounds/    # Backgrounds adicionais
│   ├── audio/
│   │   ├── music/          # Trilha sonora
│   │   ├── sfx/            # Efeitos sonoros
│   │   └── ambient/        # Sons ambiente
│   ├── video/              # Vídeos e animações
│   └── python/             # Scripts Python extras
├── gui/                    # Assets da interface
├── tl/
│   ├── english/            # Tradução inglês
│   ├── spanish/            # Tradução espanhol
│   └── portuguese/         # Tradução português
├── saves/                  # Saves do jogo
├── builds/                 # Builds compiladas
├── simulacrum_protocol_GDD.md
├── simulacrum_protocol_diretrizes.md
├── simulacrum_protocol_projeto.md
└── simulacrum_protocol_0_to_publisher.md
```

## Requisitos

- Ren'Py 8.x ou superior
- Python 3.x (incluído no Ren'Py)

## Como Abrir no Ren'Py

1. Abra o Ren'Py Launcher
2. Clique em "Add Existing Project"
3. Selecione a pasta `simulacrum_protocol`
4. O projeto aparecerá na lista
5. Clique em "Run" para testar

## Desenvolvimento

- **Engine:** Ren'Py
- **Linguagem:** Python + Ren'Py Script
- **Resolução:** 1920x1080
- **Idiomas:** PT-BR, EN, ES

## Próximos Passos

- [ ] Adicionar assets visuais (renders 3D)
- [ ] Adicionar trilha sonora
- [ ] Implementar sistema de Fragmentos Binários
- [ ] Testar gameplay completo
- [ ] Traduzir para EN e ES
- [ ] Compilar build para distribuição
