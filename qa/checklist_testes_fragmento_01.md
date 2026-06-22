# Checklist de Testes — Fragmento 01: Sincronia Morta

---

## PRÉ-TESTE

### Setup
- [ ] Ren'Py instalado (versão 8.x+)
- [ ] Projeto aberto no Ren'Py
- [ ] Nenhum save existente
- [ ] Idioma definido como Português (BR)
- [ ] Volume em 50%

### Ambiente
- [ ] Monitor 1920x1080
- [ ] Modo janela
- [ ] Sem outros programas rodando

---

## TESTE 1: SPLASHSCREEN

### Procedimento
1. Iniciar o jogo
2. Observar sequência de boot

### Checkpoints
- [ ] Tela preta aparece
- [ ] Texto "> Inicializando sistema..." aparece
- [ ] Texto "> Carregando memória neural..." aparece
- [ ] Texto de erro aparece (vermelho)
- [ ] Texto "> Sincronizando com terminal..." aparece
- [ ] Transição para menu principal funciona
- [ ] Duração total: ~4 segundos

---

## TESTE 2: MENU PRINCIPAL

### Procedimento
1. Observar menu principal
2. Testar cada botão

### Checkpoints
- [ ] Título "SIMULACRUM PROTOCOL" aparece
- [ ] Subtítulo aparece
- [ ] Botão "Iniciar Jogo" funciona
- [ ] Botão "Continuar" funciona (aparece lista de saves)
- [ ] Botão "Opções" funciona
- [ ] Botão "Sair" funciona (pede confirmação)
- [ ] Efeito de chuva animado

---

## TESTE 3: ABERTURA (ATO I)

### Procedimento
1. Clicar "Iniciar Jogo"
2. Assistir sequência de abertura

### Checkpoints
- [ ] Kaelith fala primeiras linhas
- [ ] Pausas entre diálogos são naturais
- [ ] Texto sobre Dante Vane aparece
- [ ] Transição para Terminal funciona
- [ ] Monólogo do Proxy inicia
- [ ] Menu do Hub aparece

---

## TESTE 4: HUB / TERMINAL

### Procedimento
1. Observar tela do Terminal
2. Testar cada opção do menu

### Checkpoints
- [ ] Título "TERMINAL DO PROXY" aparece
- [ ] Barra de Sincronia visível (0%)
- [ ] Contador de Fragmentos (0/15)
- [ ] Botão "Acessar Fragmento 01" funciona
- [ ] Botão "Ver Fragmentos Coletados" funciona
- [ ] Botão "Ver Arquivo de Lore" funciona
- [ ] Botão "Ver Estatísticas" funciona
- [ ] Botão "Ver Conquistas" funciona
- [ ] Botão "Conversar com Kaelith" funciona
- [ ] Botão "Sair" funciona

---

## TESTE 5: FRAGMENTO 01 — ENTRADA

### Procedimento
1. Acessar Fragmento 01
2. Assistir sequência de entrada

### Checkpoints
- [ ] Tela de conexão neural aparece
- [ ] Textos de status aparecem
- [ ] Transição para quarto funciona
- [ ] Elena aparece (de costas)
- [ ] Diálogo inicial funciona
- [ ] Menu de escolhas aparece

---

## TESTE 6: CALIBRAÇÃO 0-25%

### Procedimento
1. Testar cada opção de escolha

### Opção A: Contato Físico
- [ ] Sincronia aumenta para ~10%
- [ ] Primeiro glitch aparece
- [ ] Fragmento 01001011 coletado
- [ ] Notificação aparece
- [ ] Segundo glitch aparece
- [ ] Fragmento 10110100 coletado
- [ ] Transição para 25-50% funciona

### Opção B: Investigar Quarto
- [ ] Detalhes do ambiente aparecem
- [ ] Glitch na moldura aparece
- [ ] Fragmento 00101110 coletado
- [ ] Computador acessado
- [ ] Glitch na tela aparece
- [ ] Fragmento 11001010 coletado
- [ ] Transição funciona

### Opção C: Conferir Equipamento
- [ ] Status do equipamento aparece
- [ ] Glitch no equipamento aparece
- [ ] Fragmento 01110010 coletado
- [ ] Transição funciona

---

## TESTE 7: CALIBRAÇÃO 25-50%

### Procedimento
1. Testar cada opção de escolha

### Opção A: Calibração Física
- [ ] Sincronia aumenta para ~40%
- [ ] Circuitos brilham sob pele de Elena
- [ ] Glitch médio aparece
- [ ] Fragmento 00110101 coletado
- [ ] Glitch lendário aparece
- [ ] Fragmento 11010011 coletado
- [ ] Transição funciona

### Opção B: Memórias Superficiais
- [ ] Flashbacks aparecem
- [ ] Glitch em flash aparece
- [ ] Fragmento 10010110 coletado
- [ ] Transição funciona

### Opção C: Testar Limites
- [ ] Sincronia sobe rapidamente
- [ ] Tela treme
- [ ] Glitches massivos aparecem
- [ ] Fragmento 00011101 coletado
- [ ] Transição funciona

---

## TESTE 8: CALIBRAÇÃO 50-75%

### Procedimento
1. Testar cada opção de escolha

### Opção A: Continuar Calibração
- [ ] Sincronia aumenta para ~65%
- [ ] Glitches constantes
- [ ] Glitch lendário aparece
- [ ] Fragmento 10100101 coletado
- [ ] Transição funciona

### Opção B: Compilar Hub
- [ ] Volta ao Hub
- [ ] Tela de compilação funciona
- [ ] Lore desbloqueada
- [ ] Opção de voltar funciona

### Opção C: Forçar 75%
- [ ] Sincronia vai para 75%
- [ ] Tela cai
- [ ] Glitches lendários aparecem
- [ ] Fragmento 01000111 coletado
- [ ] Transição funciona

---

## TESTE 9: CALIBRAÇÃO 75-100%

### Procedimento
1. Testar cada opção de escolha

### Opção A: Procurar Fragmento
- [ ] Contato íntimo
- [ ] Glitch lendário final aparece
- [ ] Fragmento 01011010 coletado
- [ ] Transição para clímax funciona

### Opção B: Sair Agora
- [ ] Volta ao Hub
- [ ] Fragmentos preservados
- [ ] Menu funciona

### Opção C: Confessar Elena
- [ ] Confissão funciona
- [ ] Elena reage
- [ ] Glitch emocional aparece
- [ ] Fragmento 11010011 coletado
- [ ] Transição funciona

---

## TESTE 10: CLÍMAX & PLOT TWIST

### Procedimento
1. Atingir 100% de Sincronia
2. Assistir sequência final

### Checkpoints
- [ ] Sincronia atinge 100%
- [ ] Tela cai completamente
- [ ] Código de erro aparece
- [ ] Alarmes tocam
- [ ] Transição para mundo real funciona
- [ ] Dante morto aparece
- [ ] Telefone toca
- [ ] Elena fala
- [ ] Foto aparece
- [ ] Kaelith revela verdade
- [ ] Game Over aparece
- [ ] "Ou... é só o começo?" aparece

---

## TESTE 11: SAVE/LOAD

### Procedimento
1. Salvar em slot 1
2. Continuar jogo
3. Carregar slot 1

### Checkpoints
- [ ] Tela de save funciona
- [ ] Slot 1 salva corretamente
- [ ] Dados preservados:
  - [ ] Sincronia
  - [ ] Fragmentos coletados
  - [ ] Lore desbloqueada
  - [ ] Progressão
- [ ] Load funciona
- [ ] Jogo retorna ao ponto salvo

---

## TESTE 12: OPÇÕES

### Procedimento
1. Acessar menu de opções
2. Testar cada configuração

### Checkpoints
- [ ] Volume da música funciona
- [ ] Volume dos efeitos funciona
- [ ] Volume da voz funciona
- [ ] Tela cheia funciona
- [ ] Velocidade do texto funciona
- [ ] Mudança de idioma funciona:
  - [ ] Português → Inglês
  - [ ] Inglês → Espanhol
  - [ ] Espanhol → Português

---

## TESTE 13: LOCALIZAÇÃO

### Procedimento
1. Testar em cada idioma

### Português (BR)
- [ ] Todos os diálogos traduzidos
- [ ] Caracteres especiais funcionam
- [ ] Layout não quebra

### Inglês (EN)
- [ ] Todos os diálogos traduzidos
- [ ] Terminologia consistente
- [ ] Layout não quebra

### Espanhol (ES)
- [ ] Todos os diálogos traduzidos
- [ ] Caracteres especiales funcionam
- [ ] Layout não quebra

---

## TESTE 14: PERFORMANCE

### Procedimento
1. Jogar por 30 minutos
2. Monitorar desempenho

### Checkpoints
- [ ] FPS mantido em 60
- [ ] Sem travamentos
- [ ] Sem memory leaks
- [ ] Uso de RAM < 500MB
- [ ] Temperatura da GPU normal

---

## TESTE 15: ESTABILIDADE

### Procedimento
1. Jogar por 1 hora
2. Testar cenários extremos

### Checkpoints
- [ ] Sem crashes
- [ ] Sem bugs visuais
- [ ] Sem bugs de áudio
- [ ] Saves funcionam após longa sessão
- [ ] Performance não degrada

---

## PÓS-TESTE

### Documentação
- [ ] Todos os bugs reportados
- [ ] Screenshots/videos anexados
- [ ] Severidade atribuída
- [ ] Passos para reproduzir documentados

### Aprovação
- [ ] Todos os testes críticos passaram
- [ ] Todos os testes altos passaram
- [ ] Bugs médios documentados
- [ ] Bugs baixos documentados
- [ ] Build aprovada para próxima fase

---

*Checklist de testes criado em 19/06/2026 para o Fragmento 01.*
