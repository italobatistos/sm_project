# Guia Visual — Simulacrum Protocol

---

## 1. PALETA DE CORES

### Cores Primárias
| Cor | Código | Uso |
|-----|--------|-----|
| Azul Neon | `#00d4ff` | Interface, Kaelith, destaque |
| Roxo Neon | `#8b00ff` | Iluminação, atmosfera |
| Azul Escuro | `#0a0a0f` | Fundo principal |

### Cores Secundárias
| Cor | Código | Uso |
|-----|--------|-----|
| Vermelho Alerta | `#ff3333` | Erros, glitches, perigo |
| Verde Terminal | `#00ff00` | Código, terminal |
| Rosa Neon | `#ff3366` | Elena, sedução |
| Branco Frio | `#ccccdd` | Texto principal |

### Cores de Apoio
| Cor | Código | Uso |
|-----|--------|-----|
| Cinza Escuro | `#333344` | Inativo |
| Cinza Médio | `#8888aa` | Idle |
| Cinza Claro | `#666688` | Small text |

---

## 2. TIPOGRAFIA

### Fontes Recomendadas
| Fonte | Uso | Estilo |
|-------|-----|--------|
| Orbitron | Títulos, Interface | Futurista, geométrica |
| Share Tech Mono | Código, Terminal | Monospace |
| Rajdhani | Texto do diálogo | Limpa, legível |
| Exo 2 | Texto geral | Moderna, versátil |

### Tamanhos
| Elemento | Tamanho | Cor |
|----------|---------|-----|
| Título principal | 72px | Azul Neon |
| Subtítulo | 36px | Roxo Neon |
| Nome do personagem | 28px | Azul Neon |
| Texto do diálogo | 24px | Branco Frio |
| Texto de interface | 22px | Cinza Médio |
| Texto pequeno | 18px | Cinza Escuro |

---

## 3. ILUMINAÇÃO

### Padrão de Iluminação
- **Direção:** Vinda de cima e lateral
- **Temperatura:** Fria (azul/roxo)
- **Intensidade:** Média-baixa (atmosfera noir)
- **Sombras:** Profundas e nítidas

### Variações por Fase

#### Fase Estável (0-24% Sincronia)
- Iluminação azul estável
- Sombras suaves
- Neon constante

#### Fase Instável (25-49% Sincronia)
- Iluminação com leves oscilações
- Sombras mais profundas
- Neon pisca levemente

#### Fase Crítica (50-74% Sincronia)
- Iluminação vermelha intermitente
- Sombras profundas e instáveis
- Glitches visuais frequentes

#### Fase de Colapso (75-100% Sincronia)
- Iluminação caótica
- Sombras distorcidas
- Neon falhando completamente

---

## 4. COMPOSIÇÃO

### Regras de Composição
1. **Terço:** Usar regra dos terços para posicionamento
2. **Profundidade:** Criar camadas (foreground, midground, background)
3. **Foco:** Guiar o olhar do jogador para pontos importantes
4. **Espaço negativo:** Usar sombras e escuridão como elementos

### Composição para Cenas

#### Cena de Diálogo
```
[Fundo do quarto]
        |
[Personagem à esquerda]  [Espaço para glitches]
        |
[Caixa de diálogo embaixo]
```

#### Cena de Investigação
```
[Fundo do quarto]
        |
[Pontos de interesse distribuídos]
        |
[Indicador de sincronia no topo]
```

#### Cena Íntima
```
[Fundo desfocado]
        |
[Personagem em destaque]
        |
[Glitches na pele visíveis]
        |
[Caixa de diálogo minimalista]
```

---

## 5. ELEMENTOS VISUAIS

### 5.1 — Glitches

#### Glitch Pequeno
- Tamanho: 30-50px
- Cor: Azul neon
- Duração: 0.5-1s
- Uso: Fragmentos coletáveis

#### Glitch Médio
- Tamanho: 100-200px
- Cor: Azul/Roxo
- Duração: 1-2s
- Uso: Avisos de instabilidade

#### Glitch Grande
- Tamanho: 300-500px
- Cor: Vermelho
- Duração: 2-3s
- Uso: Fase crítica/colapso

### 5.2 — Partículas

#### Chuva
- Direção: Vertical, levemente inclinada
- Velocidade: Média
- Cor: Azul claro translúcido
- Densidade: Média-alta

#### Poeira Digital
- Movimento: Flutuante, lento
- Cor: Azul neon translúcido
- Tamanho: Pequeno (2-5px)
- Densidade: Baixa

#### Faíscas
- Origem: Circuitos, interfaces
- Cor: Azul/branco
- Velocidade: Rápida
- Densidade: Eventual

### 5.3 — Efeitos de Tela

#### Scanlines
- Espessura: 1px
- Espaçamento: 2px
- Opacidade: 10-20%
- Cor: Preto

#### Vignette
- Intensidade: Média
- Cor: Preto
- Opacidade: 30-50%

#### Chromatic Aberration
- Intensidade: Baixa (sutil)
- Uso: Apenas em momentos de glitch

---

## 6. ESTILOS POR PERSONAGEM

### Elena Vane
- **Cores:** Rosa neon, vermelho, branco
- **Iluminação:** Quente (quando sedutora), fria (quando ameaçadora)
- **Expressões:** Fria → sedutora → vulnerável → dominadora
- **Roupas:** Transparente (simulação), elegante (real)
- **Tecnologia:** Circuitos sob a pele, interfaces flutuantes

### Kaelith
- **Cores:** Azul neon, ciano, branco
- **Iluminação:** Holográfica, etérea
- **Formas:** Humanóide → abstrata → corrompida
- **Efeitos:** Transparência, partículas de dados
- **Personalidade:** Visual sarcástico, manipulador

### Proxy
- **Cores:** Cinza, azul escuro, branco
- **Iluminação:** Sombria, reflexos
- **Pose:** Dominante (terminal), vulnerável (mundo real)
- **Expressão:** Focada → confusa → chocada
- **Roupas:** Casual (terminal), militar (flashback)

---

## 7. TRANSIÇÕES

### Entre Cenas
| De | Para | Transição | Duração |
|----|------|-----------|---------|
| Menu | Jogo | Fade | 1s |
| Hub | Simulação | Glitch | 0.5s |
| Simulação | Hub | Fade | 1s |
| Realidade | Simulação | Code scroll | 1.5s |
| Simulação | Realidade | Collapse | 2s |

### Entre Estados
| De | Para | Transição | Duração |
|----|------|-----------|---------|
| Estável | Instável | Flicker | 0.3s |
| Instável | Crítico | Glitch | 0.5s |
| Crítico | Colapso | Collapse | 1s |

---

## 8. EXEMPLOS DE REFERÊNCIA

### Filmes/Séries
- Blade Runner 2049 (iluminação, composição)
- Ghost in the Shell (2017) (estética cyberpunk)
- Altered Carbon (atmosfera noir)
- The Matrix (efeitos de código)

### Jogos
- Cyberpunk 2077 (estética geral)
- Observer (atmosfera de terror digital)
- VA-11 Hall-A (estilo visual de VN cyberpunk)
- Remember Me (mecânica de memória)

### Arte
- Syd Mead (conceitos cyberpunk)
- Masamune Shirow (Ghost in the Shell manga)
- Katsuhiro Otomo (Akira)
- Moebius (composição e cor)

---

*Guia visual gerado em 19/06/2026 para o projeto Simulacrum Protocol.*
