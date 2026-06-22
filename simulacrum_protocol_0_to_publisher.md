# Simulacrum Protocol — 0 to Publisher: Step-by-Step Completo

---

## STEP-00: FUNDAMENTAÇÃO & PLANEJAMENTO INICIAL

### 00.1 — Definição do Escopo
- [ ] Consolidar o GDD (Documento de Design de Jogo) como referência central
- [ ] Definir o escopo do **Fragmento de Memória 01: "Sincronia Morta"** como MVP (Mínimo Viável)
- [ ] Estabelecer o escopo do conteúdo adulto (classificação etária, limites criativos)
- [ ] Decidir o modelo de monetização: Patreon/Subscribestar como base, Itch.io para demo gratuita

### 00.2 — Definição do Público-Alvo
- [ ] Mapear o público: jogadores de visual novels + fãs de cyberpunk + conteúdo adulto premium
- [ ] Analisar concorrentes diretos (jogos similares no Ren'Py com 3D e temática cyberpunk)
- [ ] Definir o diferencial competitivo: Fragmentos Binários + narrativa noir + renders 3D fotorrealistas

### 00.3 — Cronograma de Alto Nível
- [ ] Montar cronograma estimado para cada fase (prazo realista para desenvolvimento solo/equipe pequena)
- [ ] Definir marcos (milestones) para entregas mensais aos patronos
- [ ] Estabelecer o ciclo de 30 dias para builds mensais

---

## STEP-01: CONFIGURAÇÃO DO AMBIENTE DE DESENVOLVIMENTO

### 01.1 — Instalação da Engine
- [ ] Instalar **Ren'Py** (última versão estável)
- [ ] Criar o projeto "Simulacrum Protocol" no Ren'Py
- [ ] Configurar o structure do projeto:
  ```
  simulacrum_protocol/
  ├── game/
  │   ├── script.rpy
  │   ├── screens.rpy
  │   ├── options.rpy
  │   ├── gui.rpy
  │   ├── images/
  │   ├── audio/
  │   ├── video/
  │   └── python/
  ├── gui/
  ├── tl/ (traduções)
  └── saves/
  ```

### 01.2 — Configuração da IDE
- [ ] Instalar **VS Code** ou **Cursor**
- [ ] Instalar extensões: Python, Ren'Py Language, Git Lens
- [ ] Configurar terminal integrado para comandos Ren'Py CLI
- [ ] Configurar Git para versionamento (repositório privado)

### 01.3 — Controle de Versão
- [ ] Inicializar repositório Git
- [ ] Criar `.gitignore` adequado (ignorar builds, saves, .rpyc)
- [ ] Configurar branch principal `main` e branch de desenvolvimento `dev`
- [ ] Definir convention de commits (ex: `feat:`, `fix:`, `art:`, `script:`)

---

## STEP-02: ARTE & ASSETS VISUAIS

### 02.1 — Ambiente & Cenários 3D
- [ ] **Daz Studio**: Modelar o quarto de Dante Vane (cenário principal do Fragmento 01)
  - Iluminação neon azul e roxa
  - Chuva contra vidros
  - Estética fria e luxuosa
- [ ] **Blender**: Pós-processamento dos renders
  - Correção de cores e iluminação volumétrica
  - Adição de glitches e artefatos digitais
  - Criação de variações de angulação
- [ ] Renderizar variações de cena (diferentes ângulos, iluminações, estados emocionais)

### 02.2 — Personagens 3D
- [ ] **Elena Vane**: Modelagem completa no Daz Studio
  - Variações de expressão facial (fria, sedutora, vulnerável, dominadora)
  - Variações de roupa (robe transparente, nudez artística, roupas de alta sociedade)
  - Variações de pose para diferentes momentos da narrativa
  - **Glitches visuais**: Renderizar versões com circuitos brilhando sob a pele, interfaces flutuantes
- [ ] **Proxy**: Modelagem (menos frequente, aparece em reflexos, hologramas)
- [ ] **Kaelith**: Forma holográfica/neon (pode ser mais abstrata e artística)

### 02.3 — Concept Art & UI
- [ ] **Midjourney/Stable Diffusion**: Gerar concept art para:
  - Interface do Terminal (Hub)
  - Design dos Fragmentos Binários
  - Arte de loading screens
  - Backgrounds adicionais
- [ ] Criar mockup da UI do jogo (menus, inventário, sistema de compilação)

### 02.4 — Glitches & Efeitos Visuais
- [ ] Criar assets de glitch art para sobreposição nas cenas
- [ ] Preparar strings binárias para inserção sutil nas imagens
- [ ] Criar variações de "janela de tempo" (estado normal → glitch ativo)

---

## STEP-03: ROTEIRO & DIÁLOGOS

### 03.1 — Roteiro Base do Fragmento 01
- [ ] Escrever o roteiro completo de "Sincronia Morta" em português
- [ ] Estruturar em blocos narrativos:
  - **Abertura**: Tela preta + código + voz de Kaelith
  - **Chegada ao quarto**: Descrição do ambiente e Elena
  - **Calibração Erótica/Estratégica**: Interação com Elena (0% → 100% sincronia)
  - **Clímax & Plot Twist**: Revelação da traição de Kaelith
- [ ] Definir os pontos de escolha do jogador (onde os Fragmentos Binários podem ser encontrados)
- [ ] Marcar as inserções de código binário nos diálogos/cenas

### 03.2 — Diálogos dos Personagens
- [ ] **Kaelith**: Tom sarcástico, manipulador, frio. Diálogos de abertura, orientação e reações
- [ ] **Elena Vane**: Tom sedutor, misterioso, vulnerável nos momentos íntimos
- [ ] **Proxy**: Tom investigador, técnico, introspectivo (monólogos internos)
- [ ] Criar variações de diálogos baseadas nas escolhas do jogador

### 03.3 — Conteúdo Adulto
- [ ] Descrever as cenas eróticas com foco na mecânica de Sincronia
- [ ] Definir como a progressão de 0% → 100% afeta visualmente as cenas
- [ ] Incluir os "glitches na pele" que revelam Fragmentos Binários durante o ato
- [ ] Escrever variações de conteúdo desbloqueável (ângulos extras, fetiches ocultos)

### 03.4 — Lore Secreta
- [ ] Escrever os arquivos secretos desbloqueáveis pelos Fragmentos Binários
- [ ] Criar a narrativa paralela que revela a verdade sobre Dante Vane
- [ ] Plantar sementes para a Chave Mestra (hackear Kaelith)
- [ ] Conectar com o arco narrativo maior (o passado apagado do Proxy)

---

## STEP-04: PROGRAMAÇÃO & SISTEMAS DO REN'PY

### 04.1 — Estrutura Base do Jogo
- [ ] Configurar `options.rpy` (resolução, nome do jogo, ícone, versão)
- [ ] Configurar `gui.rpy` (tema visual cyberpunk: neon, fontes futuristas, cores escuras)
- [ ] Criar tela de título (Title Screen) com estética de terminal booting
- [ ] Implementar sistema de save/load com múltiplos slots
- [ ] Configurar idiomas (PT-BR, EN, ES) via sistema `tl/` do Ren'Py

### 04.2 — Sistema de Navegação & Hub (Terminal)
- [ ] Criar a tela do Terminal do Proxy (Hub principal)
- [ ] Implementar menu de seleção de Fragmentos de Memória
- [ ] Criar tela de "Compilação de Fragmentos" (inventário de códigos coletados)
- [ ] Implementar loja de upgrades de hardware (comprar itens no Hub)
- [ ] Criar tela de interação com Kaelith no Hub

### 04.3 — Sistema de Fragmentos Binários
- [ ] Criar classe `FragmentoBinario` em Python:
  ```python
  class FragmentoBinario:
      def __init__(self, codigo, raridade, revela):
          self.codigo = codigo      # ex: "01001011"
          self.raridade = raridade  # comum, raro, lendário
          self.revela = revela      # tipo de conteúdo desbloqueado
          self.coletado = False
          self.momento = None       # timestamp da cena onde foi encontrado
  ```
- [ ] Implementar sistema de detecção de clique em glitches (Janelas de Tempo)
- [ ] Criar indicador visual de progresso de coleta na tela
- [ ] Implementar sistema de "compilação" no Hub (agrupar fragmentos → desbloqueio)

### 04.4 — Sistema de Sincronia (Barra de Progresso)
- [ ] Criar variável global `sincronia` (0% → 100%)
- [ ] Vincular progressão da sincronia às interações com Elena
- [ ] Implementar efeitos visuais na tela conforme a sincronia sobe:
  - 0-25%: Estável, poucos glitches
  - 25-50%: Glitches mais frequentes, fragmentos começam a aparecer
  - 50-75%: Instabilidade visual, oportunidades de coleta aumentam
  - 75-99%: Glitches massivos, todos os fragmentos disponíveis
  - 100%: Colapso da simulação (plot twist)

### 04.5 — Sistema de Conteúdo Desbloqueável
- [ ] Implementar flags de desbloqueio por fragmentos coletados
- [ ] Criar sistema de "ângulos extras" (variações de câmera nas cenas)
- [ ] Implementar conteúdo adulto oculto (fetiches, poses extras)
- [ ] Criar tela de "Arquivo Secreto" para lore desbloqueada

### 04.6 — Áudio & Música
- [ ] Criar/obter trilha sonora cyberpunk noir (lo-fi, synthwave, dark ambient)
  - Música do Hub/Terminal
  - Música da Simulação
  - Música de tensão (durante caça de glitches)
  - Música do clímax/plot twist
- [ ] Implementar efeitos sonoros:
  - Sons de glitch digital
  - Sons de interface (cliques, notificações, compilação)
  - Ambiente: chuva, vento, circuitos
- [ ] Configurar transições suaves entre faixas conforme o estado do jogo

---

## STEP-05: LOCALIZAÇÃO & TRADUÇÃO

### 05.1 — Preparação dos Arquivos de Tradução
- [ ] Extrair todas as strings do jogo para arquivos `.rpym`
- [ ] Criar estrutura de pastas por idioma:
  ```
  tl/
  ├── english/
  ├── spanish/
  └── portuguese/
  ```
- [ ] Configurar o Ren'Py para suporte nativo a 3 idiomas

### 05.2 — Tradução
- [ ] Traduzir roteiro e diálogos para **Inglês**
- [ ] Traduzir roteiro e diálogos para **Espanhol**
- [ ] Revisar português (idioma base) para garantir qualidade
- [ ] Usar **Poedit** ou extensão de tradução no VS Code para gerenciar arquivos `.rpym`
- [ ] Revisar traduções com falantes nativos de cada idioma

### 05.3 — Teste de Localização
- [ ] Testar o jogo em cada idioma (verificar quebras de layout, textos que não cabem)
- [ ] Ajustar fontes e tamanhos para cada idioma
- [ ] Verificar que todas as strings foram traduzidas (não deixar em inglês por acidente)

---

## STEP-06: TESTE & QA (Quality Assurance)

### 06.1 — Testes Técnicos
- [ ] Testar save/load em todos os pontos do jogo
- [ ] Verificar memory leaks (jogos Ren'Py podem consumir RAM com renders 3D)
- [ ] Testar em diferentes resoluções de tela
- [ ] Verificar performance (FPS, tempo de carregamento de imagens)
- [ ] Testar em Windows, macOS e Linux (Ren'Py é cross-platform)
- [ ] Testar versão mobile (Android via Ren'Py, se aplicável)

### 06.2 — Testes de Gameplay
- [ ] Verificar que todos os Fragmentos Binários são encontráveis
- [ ] Testar as Janelas de Tempo (tempo de clique nos glitches)
- [ ] Verificar que a barra de Sincronia progressa corretamente
- [ ] Testar todos os caminhos narrativos (múltiplos finais/reviravoltas)
- [ ] Verificar que o conteúdo desbloqueável funciona (fragmentos → desbloqueios)
- [ ] Testar a compilação de fragmentos no Hub

### 06.3 — Testes de Conteúdo Adulto
- [ ] Verificar que todas as cenas eróticas são exibidas corretamente
- [ ] Testar a progressão de nudez/conteúdo conforme a Sincronia
- [ ] Verificar que glitches na pele aparecem nos momentos corretos
- [ ] Testar conteúdo desbloqueável (ângulos extras, fetiches)

### 06.4 — Testes de Narrativa
- [ ] Verificar coerência da história (continuidade lógica)
- [ ] Testar que as escolhas do jogador afetam a narrativa
- [ ] Verificar que a lore secreta é acessível e compreensível
- [ ] Confirmar que o plot twist é impactante e funciona tecnicamente

### 06.5 — Testes de Localização
- [ ] Jogo completo em Português (PT-BR) — sem erros
- [ ] Jogo completo em Inglês (EN) — sem erros
- [ ] Jogo completo em Espanhol (ES) — sem erros

---

## STEP-07: CONSTRUÇÃO DA COMUNIDADE & MARKETING

### 07.1 — Presença Online
- [ ] Criar servidor **Discord** do projeto
  - Canais: #anúncios, #devlogs, #bate-papo, #sugestões, #bugs, #arte
  - Configurar bots (moderação, votação, ranking)
  - Criar sistema de votação para rumos da história (para patronos)
- [ ] Criar perfil **Twitter/X** com identidade visual cyberpunk
- [ ] Criar perfil **Instagram** para postar renders e behind-the-scenes
- [ ] Criar canal **YouTube** ou **TikTok** para trailers e devlogs em vídeo

### 07.2 — Conteúdo de Marketing
- [ ] Criar **Key Art** (arte principal do jogo para capas e thumbnails)
- [ ] Criar **trailer curto** (30-60 segundos) com estética cyberpunk
- [ ] Criar **trailer extended** (2-3 minutos) mostrando gameplay
- [ ] Preparar **screenshots** de alta qualidade das cenas
- [ ] Criar **GIFs** dos glitches e mecânicas de Fragmentos Binários
- [ ] Escrever **descrição do jogo** para cada plataforma (PT-BR, EN, ES)

### 07.3 — DevLogs & Transparência
- [ ] Criar template de DevLog para Patreon/Subscribestar
- [ ] Preparar primeiro DevLog: "A Origem do Simulacrum Protocol"
- [ ] Planejar calendário de DevLogs mensais (alinhados com builds)
- [ ] Criar conteúdo behind-the-scenes: processos de render 3D,写下 código, decisões de design

---

## STEP-08: MONETIZAÇÃO & PLATAFORMAS

### 08.1 — Patreon
- [ ] Criar página no **Patreon**
- [ ] Definir tiers de assinatura:
  - **Tier 1 — Acesso Básico**: Acesso a builds mensais, nome nos créditos
  - **Tier 2 — Investigador**: + Conteúdo extra, wallpapers, trilha sonora
  - **Tier 3 — Proxy Elite**: + Votação em escolhas narrativas, acesso antecipado, conteúdo adulto expandido
  - **Tier 4 — Hacker**: + Acesso ao Discord privado, participação em decisões de design, builds semanais
- [ ] Configurar perks de cada tier
- [ ] Criar post de lançamento com trailer e Key Art
- [ ] Definir preço em USD (padrão da plataforma)

### 08.2 — Subscribestar (Alternativa)
- [ ] Criar página no **Subscribestar**
- [ ] Configurar os mesmos tiers do Patreon
- [ ] Usar como alternativa para patronos que preferem a plataforma

### 08.3 — Itch.io (Demo Gratuita)
- [ ] Criar página no **Itch.io**
- [ ] Publicar **Build Demo 0.1** (gratuita)
  - Versão reduzida do Fragmento 01
  - Mostra a mecânica de Fragmentos Binários
  - Contém uma cena erótica de amostra
  - Termina no cliffhanger do plot twist
- [ ] Configurar "Pay What You Want" (doação opcional)
- [ ] Incluir link para Patreon/Subscribestar na demo
- [ ] Escrever descrição otimizada para SEO (palavras-chave: cyberpunk, visual novel, adult, noir)

### 08.4 — Steam (Fase Futura)
- [ ] Avaliar viabilidade de publicação na Steam (requer censura de conteúdo adulto)
- [ ] Se sim, preparar versão "Steam Cut" + versão adulta via patch separately
- [ ] Requisitos: página de store, trailer, screenshots, Early Access plan

---

## STEP-09: BUILD FINAL & PUBLICAÇÃO

### 09.1 — Build da Demo
- [ ] Compilar build final da **Demo 0.1** via Ren'Py
- [ ] Testar build em todas as plataformas (Windows, macOS, Linux)
- [ ] Verificar tamanho do pacote (otimizar imagens se necessário)
- [ ] Gerar builds separadas por plataforma

### 09.2 — Build Mensal (Patreon)
- [ ] Compilar build do mês para distribuição aos patronos
- [ ] Incluir changelog detalhado das mudanças
- [ ] Upload para Patreon (via link direto ou Google Drive/Dropbox)
- [ ] Postar DevLog correspondente

### 09.3 — Publicação da Demo no Itch.io
- [ ] Upload da Demo 0.1 no Itch.io
- [ ] Configurar página: título, descrição, screenshots, trailer, tags
- [ ] Publicar e monitorar feedback nos primeiros 7 dias
- [ ] Responder a todos os comentários e bug reports

### 09.4 — Divulgação do Lançamento
- [ ] Postar trailer no Twitter/X, YouTube, TikTok
- [ ] Enviar para canais de conteúdo indie (YouTubers, streamers)
- [ ] Postar em subreddits relevantes (r/visualnovels, r/indiegaming, r/cyberpunk)
- [ ] Postar em fóruns de visual novels (Lemma Soft, VNDB)
- [ ] Criar thread no Discord de servidores de VN indie

---

## STEP-10: PÓS-PUBLICAÇÃO & MANUTENÇÃO

### 10.1 — Monitoramento
- [ ] Acompanhar métricas: downloads no Itch.io, assinantes no Patreon, membros no Discord
- [ ] Monitorar reviews e feedback dos jogadores
- [ ] Rastrear bugs reportados (criar sistema de issues)

### 10.2 — Comunidade
- [ ] Responder feedback no Discord diariamente
- [ ] Realizar enquetes para decisões narrativas (exclusivo para patronos)
- [ ] Postar atualizações semanais de progresso
- [ ] Organizar eventos especiais (AMA, sorteios, challenges)

### 10.3 — Atualizações
- [ ] Lançar builds mensais conforme o cronograma
- [ ] Corrigir bugs reportados pela comunidade
- [ ] Implementar sugestões da comunidade quando alinhadas com a visão do jogo
- [ ] Expandir o jogo: novos Fragmentos de Memória, novos personagens, novas mecânicas

### 10.4 — Escopo Futuro
- [ ] **Fragmento de Memória 02**: Novo alvo, nova simulação, novos segredos
- [ ] **Sistema de Reputação**: Consequências das escolhas ao longo do jogo
- [ ] **Modo New Game+**: Replay com fragmentos já coletados e lore desbloqueada
- [ ] **Expansão da Chave Mestra**: Hackear Kaelith como objetivo de fim de jogo

---

## RESUMO DOS STEPS

| Step | Fase | Dependências |
|------|------|--------------|
| 00 | Fundamentação & Planejamento | Nenhuma |
| 01 | Ambiente de Desenvolvimento | Step 00 |
| 02 | Arte & Assets Visuais | Step 01 |
| 03 | Roteiro & Diálogos | Step 00 |
| 04 | Programação & Sistemas | Steps 01, 02, 03 |
| 05 | Localização & Tradução | Step 03 |
| 06 | Teste & QA | Steps 02, 03, 04, 05 |
| 07 | Comunidade & Marketing | Step 00 (pode iniciar em paralelo) |
| 08 | Monetização & Plataformas | Step 07 |
| 09 | Build Final & Publicação | Steps 06, 07, 08 |
| 10 | Pós-Publicação & Manutenção | Step 09 |

---

## NOTAS IMPORTANTES

1. **Steps paralelos**: Steps 02 (Arte) e 03 (Roteiro) podem acontecer simultaneamente. Step 07 (Marketing) pode iniciar desde o Step 00.

2. **MVP primeiro**: Foque no Fragmento 01 completo antes de expandir. A demo no Itch.io é sua vitrine para atrair patronos.

3. **Ciclo mensal**: O modelo de negócio depende de builds mensais. Mantenha um cronograma realista e cumpra prazos.

4. **Comunidade é tudo**: No modelo Patreon, a comunidade é sua base de receita. Invista tempo nela desde o início.

5. **Flexibilidade narrativa**: O sistema de votação no Discord permite que patronos influenciem a história — isso aumenta o engajamento e o valor percecido.

---

*Documento gerado em 19/06/2026 para o projeto Simulacrum Protocol.*
