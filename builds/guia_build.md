# Guia de Build — Simulacrum Protocol

---

## 1. VISÃO GERAL

### 1.1 — Objetivo
Compilar o jogo em formatos executáveis para todas as plataformas alvo (Windows, macOS, Linux).

### 1.2 — Plataformas Alvo
| Plataforma | Formato | Prioridade |
|------------|---------|------------|
| Windows 10/11 | .exe | Alta |
| macOS 12+ | .app | Média |
| Linux (Ubuntu) | Executável | Média |

### 1.3 — Pré-requisitos
- [ ] Ren'Py 8.x instalado
- [ ] Projeto aberto no Ren'Py
- [ ] Todos os assets incluídos
- [ ] Todos os scripts compilados
- [ ] Testes básicos realizados

---

## 2. PROCESSO DE BUILD

### 2.1 — Build via Ren'Py Launcher

#### Passo 1: Abrir Launcher
1. Iniciar Ren'Py
2. Selecionar projeto "Simulacrum Protocol"

#### Passo 2: Selecionar Build
1. Clicar "Build Distributions"
2. Selecionar plataformas:
   - [x] Windows
   - [x] macOS
   - [x] Linux

#### Passo 3: Configurar Build
1. **Application Name:** Simulacrum Protocol
2. **Version:** [versão atual]
3. **Build Directory:** builds/
4. **Icon:** game/gui/icon.png

#### Passo 4: Compilar
1. Clicar "Build"
2. Aguardar compilação (~5-15 minutos)
3. Verificar erros no log

### 2.2 — Build via Comando

#### Windows
```bash
renpy.sh . distribution
```

#### macOS
```bash
./renpy.sh . distribution
```

#### Linux
```bash
renpy.sh . distribution
```

### 2.3 — Estrutura de Output

```
builds/
├── windows/
│   └── SimulacrumProtocol-0.1.0/
│       ├── SimulacrumProtocol.exe
│       ├── game/
│       │   ├── script.rpyb
│       │   ├── images/
│       │   ├── audio/
│       │   └── ...
│       ├── lib/
│       │   ├── windows-i686/
│       │   └── windows-x86_64/
│       └── renpy/
├── mac/
│   └── SimulacrumProtocol-0.1.0.app/
│       └── Contents/
│           ├── MacOS/
│           ├── Resources/
│           └── Info.plist
├── linux/
│   └── SimulacrumProtocol-0.1.0/
│       ├── SimulacrumProtocol.sh
│       ├── game/
│       ├── lib/
│       └── renpy/
└── SimulacrumProtocol-0.1.0-update.zip
```

---

## 3. CONFIGURAÇÃO DE BUILD

### 3.1 — options.rpy

```python
## Configurações de Build
define build.name = "SimulacrumProtocol"
define build.version = "0.1.0"

## Classificação
define build.classify("**~") = None
define build.classify("**.bak") = None
define build.classify("**/.**") = None
define build.classify("**/#**") = None
define build.classify("**/thumbs.db") = None

## Executáveis
define build.classify("**.exe") = "application"
define build.classify("**.app") = "application"
define build.classify("**.sh") = "application"

## Assets
define build.classify("**.png") = "image"
define build.classify("**.jpg") = "image"
define build.classify("**.jpeg") = "image"
define build.classify("**.webp") = "image"
define build.classify("**.mp3") = "audio"
define build.classify("**.ogg") = "audio"
define build.classify("**.opus") = "audio"
define build.classify("**.mp4") = "video"
define build.classify("**.webm") = "video"

## Scripts
define build.classify("**.rpy") = None
define build.classify("**.rpym") = None
define build.classify("**.rpyb") = "archive"
define build.classify("**.rpymc") = "archive"
```

### 3.2 — build.cfg

```ini
[build]
name = Simulacrum Protocol
version = 0.1.0
directory = builds

[windows]
enabled = true
icon = game/gui/icon.png

[mac]
enabled = true
icon = game/gui/icon.icns

[linux]
enabled = true
```

---

## 4. OTIMIZAÇÃO DE BUILD

### 4.1 — Compressão de Assets

#### Imagens
- **Formato:** PNG otimizado
- **Ferramenta:** TinyPNG, ImageOptim
- **Redução esperada:** 30-50%

#### Áudio
- **Formato:** OGG (primário), MP3 (fallback)
- **Bitrate:** 128-192kbps
- **Redução esperada:** 40-60%

#### Vídeo
- **Formato:** WebM (primário), MP4 (fallback)
- **Resolução:** 720p (se applicável)
- **Redução esperada:** 50-70%

### 4.2 — Remover Arquivos Não Necessários

#### Arquivos para Excluir
```
*.rpy (fontes)
*.rpym (fontes tradução)
*.bak
*.tmp
thumbs.db
.DS_Store
```

#### Arquivos para Manter
```
*.rpyb (compilados)
*.rpymc (compilados tradução)
*.png
*.jpg
*.ogg
*.mp3
*.mp4
*.webm
```

### 4.3 — Tamanho Esperado

| Componente | Tamanho |
|------------|---------|
| Executável | 50-100 MB |
| Scripts | 5-10 MB |
| Imagens | 200-500 MB |
| Áudio | 50-100 MB |
| **Total** | **300-700 MB** |

---

## 5. TESTE DE BUILD

### 5.1 — Checklist de Build

#### Windows
- [ ] Executável inicia
- [ ] Tela de título aparece
- [ ] Menu funciona
- [ ] Save/Load funciona
- [ ] Áudio toca
- [ ] Sem crashes
- [ ] Resolução correta

#### macOS
- [ ] App inicia
- [ ] Gatekeeper não bloqueia
- [ ] Permissões corretas
- [ ] Funciona em Retina
- [ ] Sem warnings no Console

#### Linux
- [ ] Script inicia
- [ ] Dependências instaladas
- [ ] Permissões de execução
- [ ] Funciona em différentes DEs

### 5.2 — Teste Automatizado

```bash
# Windows
SimulacrumProtocol.exe --test

# macOS
./SimulacrumProtocol.app/Contents/MacOS/SimulacrumProtocol --test

# Linux
./SimulacrumProtocol.sh --test
```

### 5.3 — Log de Build

```
## Build Log — v0.1.0

### Data: DD/MM/AAAA HH:MM

### Plataformas
- [x] Windows (OK)
- [x] macOS (OK)
- [x] Linux (OK)

### Tamanhos
- Windows: 450 MB
- macOS: 480 MB
- Linux: 420 MB

### Erros
- Nenhum

### Warnings
- Nenhum

### Status: ✅ APROVADO
```

---

## 6. EMPACOTAMENTO

### 6.1 — Windows

#### Formato: ZIP
```
SimulacrumProtocol-0.1.0-windows.zip
├── SimulacrumProtocol.exe
├── game/
├── lib/
└── renpy/
```

#### Formato: 7z (opcional, menor)
```
SimulacrumProtocol-0.1.0-windows.7z
```

### 6.2 — macOS

#### Formato: ZIP
```
SimulacrumProtocol-0.1.0-mac.zip
└── SimulacrumProtocol.app
```

#### Formato: DMG (opcional, profissional)
```
SimulacrumProtocol-0.1.0.dmg
```

### 6.3 — Linux

#### Formato: ZIP
```
SimulacrumProtocol-0.1.0-linux.zip
├── SimulacrumProtocol.sh
├── game/
├── lib/
└── renpy/
```

#### Formato: TAR.GZ
```
SimulacrumProtocol-0.1.0-linux.tar.gz
```

### 6.4 — Update Package

#### Formato: ZIP
```
SimulacrumProtocol-0.1.0-update.zip
├── game/
│   ├── script.rpyb
│   └── ...
└── update.txt
```

---

## 7. VERSIONAMENTO

### 7.1 — Formato de Versão

```
MAJOR.MINOR.PATCH

Exemplo: 0.1.0
```

#### Significado
- **MAJOR:** Mudanças que quebram compatibilidade
- **MINOR:** Novas funcionalidades
- **PATCH:** Correções de bugs

### 7.2 — Histórico de Versões

| Versão | Data | Descrição |
|--------|------|-----------|
| 0.1.0 | DD/MM/AAAA | Demo inicial |
| 0.1.1 | DD/MM/AAAA | Bug fixes |
| 0.2.0 | DD/MM/AAAA | Novas features |
| 1.0.0 | DD/MM/AAAA | Lançamento oficial |

### 7.3 — Changelog

```markdown
# Changelog

## [0.1.1] - DD/MM/AAAA

### Fixed
- Crash no save/load
- Texto incorreto em PT-BR
- Audio não toca em cenas

### Changed
- Performance melhorada
- UI atualizada

### Added
- Novo wallpaper
- 2 novos fragmentos

## [0.1.0] - DD/MM/AAAA

### Added
- Fragmento 01 completo
- Sistema de Sincronia
- Sistema de Fragmentos
- 3 idiomas
- Save/Load
```

---

## 8. DISTRIBUIÇÃO

### 8.1 — Para Patreon

#### Upload
1. Criar post no Patreon
2. Anexar arquivos ZIP
3. Adicionar changelog
4. Publicar

#### Organização
```
Patreon Post:
├── Título: Build v0.1.1
├── Corpo: Changelog + instruções
├── Anexos:
│   ├── SimulacrumProtocol-0.1.1-windows.zip
│   ├── SimulacrumProtocol-0.1.1-mac.zip
│   └── SimulacrumProtocol-0.1.1-linux.zip
└── Tags: build, update, v0.1.1
```

### 8.2 — Para Itch.io

#### Upload
1. Acessar painel do Itch.io
2. Clicar "Edit game"
3. Upload de novas versões
4. Atualizar changelog

### 8.3 — Para Discord

#### Upload
1. Comprimir em ZIP
2. Enviar no canal #builds
3. Adicionar changelog
4. Fixar mensagem

---

## 9. CHECKLIST DE BUILD

### Pré-Build
- [ ] Todos os testes passaram
- [ ] Nenhum bug crítico
- [ ] Assets finais incluídos
- [ ] Scripts compilados
- [ ] Traduções atualizadas

### Build
- [ ] Build Windows criada
- [ ] Build macOS criada
- [ ] Build Linux criada
- [ ] Tamanhos verificados
- [ ] Logs revisados

### Pós-Build
- [ ] Teste em cada plataforma
- [ ] ZIPs criados
- [ ] Changelog escrito
- [ ] Upload para Patreon
- [ ] Upload para Itch.io
- [ ] Notificação no Discord

---

## 10. PROBLEMAS COMUNS

### 10.1 — Build Falha

#### Causas
- Assets faltando
- Scripts com erro
- Permissões incorretas

#### Soluções
- Verificar logs
- Testar no editor
- Verificar caminhos

### 10.2 — Executável Não Inicia

#### Causas
- Dependências faltando
- Antivírus bloqueando
- Permissões de execução

#### Soluções
- Instalar dependências
- Adicionar exceção no antivírus
- `chmod +x` no Linux

### 10.3 — Assets Não Carregam

#### Causas
- Caminhos incorretos
- Arquivos corrompidos
- Case sensitivity

#### Soluções
- Verificar nomes de arquivo
- Re-download de assets
- Usar minúsculos

---

*Guia de build criado em 19/06/2026.*
