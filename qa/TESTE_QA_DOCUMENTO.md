# Teste & QA — Simulacrum Protocol
## Documento Principal de Quality Assurance

---

## 1. VISÃO GERAL

### 1.1 — Objetivo
Garantir que o jogo funcione corretamente em todas as plataformas, com todos os sistemas operacionais, sem erros críticos, e proporcionando a experiência desejada ao jogador.

### 1.2 — Escopo de Testes
- Testes técnicos (engine, performance, compatibilidade)
- Testes de gameplay (mecânicas, fluxo, lógica)
- Testes de conteúdo (roteiro, tradução, arte)
- Testes de localização (3 idiomas)
- Testes de acessibilidade

### 1.3 — Plataformas Alvo
| Plataforma | Prioridade | Status |
|------------|------------|--------|
| Windows 10/11 | Alta | Pendente |
| macOS 12+ | Média | Pendente |
| Linux (Ubuntu) | Média | Pendente |
| Android (futuro) | Baixa | Não iniciado |

---

## 2. TESTES TÉCNICOS

### 2.1 — Instalação e Setup
- [ ] Jogo inicia sem erros
- [ ] Configurações são salvas corretamente
- [ ] Saves funcionam (save/load)
- [ ] Idioma é preservado entre sessões

### 2.2 — Performance
- [ ] FPS mínimo: 30 FPS
- [ ] FPS recomendado: 60 FPS
- [ ] Tempo de carregamento < 5 segundos
- [ ] Sem memory leaks após 30 minutos
- [ ] Uso de RAM < 500MB

### 2.3 — Compatibilidade
- [ ] Testar em resoluções: 1280x720, 1920x1080, 2560x1440, 3840x2160
- [ ] Testar em modo janela e tela cheia
- [ ] Testar com diferentes GPUs (NVIDIA, AMD, Intel)
- [ ] Testar com diferentes CPUs

### 2.4 — Estabilidade
- [ ] Sem crashes após 1 hora de gameplay
- [ ] Sem crashes ao salvar/carregar
- [ ] Sem crashes ao mudar idioma
- [ ] Sem crashes ao acessar menus

---

## 3. TESTES DE GAMEPLAY

### 3.1 — Fluxo Principal
- [ ] Intro funciona corretamente
- [ ] Hub/Terminal acessível
- [ ] Fragmento 01 inicia sem erros
- [ ] Calibração progressa corretamente
- [ ] Plot twist funciona
- [ ] Game Over aparece

### 3.2 — Sistema de Sincronia
- [ ] Barra de progresso aparece
- [ ] Sincronia aumenta corretamente
- [ ] Sincronia diminui corretamente
- [ ] Fases mudam corretamente:
  - [ ] 0-24%: Estável (verde)
  - [ ] 25-49%: Instável (amarelo)
  - [ ] 50-74%: Crítico (laranja)
  - [ ] 75-100%: Colapso (vermelho)
- [ ] Eventos de fase disparam corretamente

### 3.3 — Sistema de Fragmentos
- [ ] Fragmentos aparecem nas cenas
- [ ] Fragmentos são clicáveis
- [ ] Fragmentos são coletados corretamente
- [ ] Inventário atualiza
- [ ] Notificações aparecem
- [ ] Lore é desbloqueada
- [ ] Conteúdo adulto é desbloqueado

### 3.4 — Sistema de Glitches
- [ ] Glitches aparecem aleatoriamente
- [ ] Glitches têm timer correto
- [ ] Glitches podem ser clicados
- [ ] Glitches expiram corretamente
- [ ] Glitches aparecem mais em fases avançadas

### 3.5 — Escolhas do Jogador
- [ ] Todas as escolhas funcionam
- [ ] Escolhas afetam o jogo corretamente
- [ ] Ramificações narrativas funcionam
- [ ] Retorno ao Hub funciona

### 3.6 — Save/Load
- [ ] Save funciona em todos os slots
- [ ] Load funciona em todos os slots
- [ ] Dados são preservados corretamente
- [ ] Progressão é mantida
- [ ] Fragmentos são preservados

---

## 4. TESTES DE CONTEÚDO

### 4.1 — Roteiro
- [ ] Todos os diálogos aparecem
- [ ] Diálogos estão no personagem correto
- [ ] Não há strings não traduzidas
- [ ] Não há typos ortográficos
- [ ] Pausas e timing estão corretos

### 4.2 — Arte
- [ ] Todos os assets estão presentes
- [ ] Assets são carregados corretamente
- [ ] Não há artefatos visuais
- [ ] Resoluções estão corretas
- [ ] Transições funcionam

### 4.3 — Áudio
- [ ] Músicas tocam corretamente
- [ ] Efeitos sonoros funcionam
- [ ] Volume é configurável
- [ ] Áudio não distorce
- [ ] Transições de áudio são suaves

### 4.4 — UI
- [ ] Botões respondem
- [ ] Menus são navegáveis
- [ ] Textos são legíveis
- [ ] Layout não quebra
- [ ] Animações funcionam

---

## 5. TESTES DE LOCALIZAÇÃO

### 5.1 — Português (BR)
- [ ] Todas as strings traduzidas
- [ ] Caracteres especiais (ã, õ, ç) funcionam
- [ ] Textos não quebram layout
- [ ] Nomes de personagens preservados
- [ ] Códigos binários preservados

### 5.2 — Inglês (EN)
- [ ] Todas as strings traduzidas
- [ ] Textos não quebram layout
- [ ] Terminologia consistente
- [ ] Expressões idiomáticas corretas
- [ ] Nomes preservados

### 5.3 — Espanhol (ES)
- [ ] Todas as strings traduzidas
- [ ] Caracteres especiales (ñ, ¿, ¡) funcionam
- [ ] Textos não quebram layout
- [ ] Gênero gramatical correto
- [ ] Nomes preservados

---

## 6. TESTES DE ACESSIBILIDADE

### 6.1 — Visual
- [ ] Texto é legível em diferentes tamanhos
- [ ] Contraste é adequado
- [ ] Cores são distinguíveis
- [ ] Não depende apenas de cor para informações

### 6.2 — Motor
- [ ] Configurações de acessibilidade funcionam
- [ ] Alto contraste opcional
- [ ] Texto grande opcional
- [ ] Velocidade de texto configurável

### 6.3 — Controles
- [ ] Navegação por teclado funciona
- [ ] Navegação por mouse funciona
- [ ] Touch screen funciona (mobile futuro)

---

## 7. TESTES DE CONTEÚDO ADULTO

### 7.1 — Conteúdo
- [ ] Cenas íntimas aparecem corretamente
- [ ] Nudez é artística e integrada
- [ ] Progressão funciona (0-100%)
- [ ] Glitches na pele aparecem
- [ ] Conteúdo desbloqueável funciona

### 7.2 — Classificação
- [ ] Versão normal: M (Mature 17+)
- [ ] Versão adulta: AO (Adults Only 18+)
- [ ] Aviso de conteúdo presente
- [ ] Controles parentais funcionam

---

## 8. MATRIZ DE TESTES

### Prioridade dos Testes
| Prioridade | Descrição | Ação |
|------------|-----------|------|
| Crítica | Jogo não inicia, crashes | Corrigir imediatamente |
| Alta | Funcionalidade quebrada | Corrigir antes do lançamento |
| Média | Bugs menores | Corrigir se possível |
| Baixa | Cosmético | Registrar para futuras versões |

### Frequência de Testes
| Fase | Frequência |
|------|------------|
| Desenvolvimento | Diário |
| Alpha | Semanal |
| Beta | 2x por semana |
| RC | Diário |
| Lançamento | Contínuo |

---

## 9. FERRAMENTAS DE TESTE

### 9.1 — Ferramentas Recomendadas
- **Ren'Py Launcher**: Teste básico
- **Console do Ren'Py**: Debug
- **Git**: Controle de versão
- **Planilha de Bugs**: Rastreamento

### 9.2 — Comandos Úteis no Ren'Py
```
# Abrir console
Shift+O

# Pular para label
renpy.jump("label_name")

# Ver variáveis
renpy.var("variable_name")

# Forçar save
renpy.save("slot")

# Forçar load
renpy.load("slot")
```

---

## 10. TEMPLATE DE BUG REPORT

```markdown
## Bug Report #[número]

**Título:** [Descrição curta]

**Severidade:** [Crítica/Alta/Média/Baixa]

**Plataforma:** [Windows/macOS/Linux]

**Passos para reproduzir:**
1. [Passo 1]
2. [Passo 2]
3. [Passo 3]

**Comportamento esperado:** [O que deveria acontecer]

**Comportamento atual:** [O que acontece]

**Screenshots/Vídeos:** [Se aplicável]

**Notas adicionais:** [Outras informações]
```

---

*Documento de QA criado em 19/06/2026 para o Simulacrum Protocol.*
