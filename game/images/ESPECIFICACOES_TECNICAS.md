# Especificações Técnicas dos Assets Visuais

---

## 1. RESOLUÇÕES PADRÃO

### Cenas (Backgrounds)
- **Resolução:** 1920x1080 px (Full HD)
- **Formato:** PNG (com transparência) ou JPG (sem transparência)
- **Perfil de Cor:** sRGB
- **DPI:** 72 (para telas)

### Personagens
- **Resolução:** 1080x1920 px (Portrait) ou 1920x1080 px (dependendo da pose)
- **Formato:** PNG com transparência
- **Perfil de Cor:** sRGB
- **DPI:** 72

### UI / Interface
- **Resolução:** Variável (ver especificações individuais)
- **Formato:** PNG com transparência
- **Perfil de Cor:** sRGB

### Glitches
- **Resolução:** 512x512 px (pequenos) ou 1920x1080 px (grandes)
- **Formato:** PNG com transparência
- **Perfil de Cor:** sRGB

---

## 2. NOMENCLATURA DE ARQUIVOS

### Backgrounds
```
bg_[nome_cena]_[versao].png
```
Exemplos:
- `bg_quarto_dante_normal.png`
- `bg_quarto_dante_corrompido.png`
- `bg_terminal_proxy.png`
- `bg_terminal_real.png`
- `bg_corredor_cyberpunk.png`

### Personagens
```
[personagem]_[pose]_[expressao]_[roupa].png
```
Exemplos:
- `elena_costas_neutro_robe.png`
- `elena_frente_sedutor_nude.png`
- `elena_glitches_sofrendo.png`
- `kaelith_secretaria.png`
- `kaelith_nevoa.png`
- `proxy_terminal_costas.png`
- `proxy_reflexo.png`

### UI
```
ui_[elemento]_[estado].png
```
Exemplos:
- `ui_botao_normal.png`
- `ui_botao_hover.png`
- `ui_botao_pressed.png`
- `ui_barra_sincronia.png`
- `ui_icone_fragmento.png`
- `ui_textbox.png`

### Glitches
```
glitch_[tipo]_[tamanho]_[cor].png
```
Exemplos:
- `glitch_codigo_pequeno_azul.png`
- `glitch_correcao_medio_roxo.png`
- `glitch_colapso_grande_vermelho.png`
- `glitch_linhas_subindo.png`

### Loading Screens
```
loading_[fase]_[texto].png
```
Exemplos:
- `loading_1_inicializando.png`
- `loading_2_memoria.png`
- `loading_3_erro.png`
- `loading_4_sincronizando.png`

---

## 3. ESPECIFICAÇÕES POR ASSET

### 3.1 — Backgrounds

| Asset | Resolução | Formato | Notas |
|-------|-----------|---------|-------|
| bg_quarto_dante_normal | 1920x1080 | PNG/JPG | Cena principal |
| bg_quarto_dante_corrompido | 1920x1080 | PNG/JPG | Versão com glitches |
| bg_terminal_proxy | 1920x1080 | PNG/JPG | Hub do jogador |
| bg_terminal_real | 1920x1080 | PNG/JPG | Mundo real |
| bg_corredor_cyberpunk | 1920x1080 | PNG/JPG | Cenas externas |

### 3.2 — Personagens

| Asset | Resolução | Formato | Notas |
|-------|-----------|---------|-------|
| elena_costas | 1080x1920 | PNG | Transparência |
| elena_frente | 1080x1920 | PNG | Transparência |
| elena_sentada | 1080x1920 | PNG | Transparência |
| elena_glitches | 1080x1920 | PNG | Versão corrompida |
| kaelith_secretaria | 1080x1920 | PNG | Holográfica |
| kaelith_nevoa | 1080x1920 | PNG | Abstrata |
| proxy_terminal | 1080x1920 | PNG | No terminal |
| proxy_reflexo | 1080x1920 | PNG | Reflexo |

### 3.3 — UI

| Asset | Resolução | Formato | Notas |
|-------|-----------|---------|-------|
| ui_textbox | 1140x200 | PNG | Caixa de diálogo |
| ui_namebox | 300x50 | PNG | Nome do personagem |
| ui_botao | 200x60 | PNG | Botão padrão |
| ui_barra_sincronia | 400x30 | PNG | Barra de progresso |
| ui_icone_fragmento | 64x64 | PNG | Ícone de fragmento |
| ui_menu_bg | 1920x1080 | PNG | Fundo do menu |

### 3.4 — Glitches

| Asset | Resolução | Formato | Notas |
|-------|-----------|---------|-------|
| glitch_codigo | 512x512 | PNG | Código binário |
| glitch_correcao | 1024x512 | PNG | Efeito de correção |
| glitch_colapso | 1920x1080 | PNG | Efeito de colapso |
| glitch_linhas | 1920x1080 | PNG | Linhas subindo |

---

## 4. PROCESSO DE CRIAÇÃO

### 4.1 — Fluxo de Trabalho

```
1. Geração (Midjourney/SD)
   ↓
2. Seleção das melhores versões
   ↓
3. Upscale para 4K
   ↓
4. Corte para resolução final
   ↓
5. Pós-processamento (Blender/Photoshop)
   ↓
6. Adição de glitches específicos
   ↓
7. Exportação no formato correto
   ↓
8. Teste no Ren'Py
```

### 4.2 — Ferramentas Recomendadas

| Etapa | Ferramenta | Uso |
|-------|------------|-----|
| Geração | Midjourney | Arte principal |
| Geração | Stable Diffusion | Variações rápidas |
| Upscale | Topaz Gigapixel | Upscale 4x |
| Corte | Photoshop | Ajuste de composição |
| Pós-processamento | Blender | Adição de glitches |
| Transparência | Photoshop | Remoção de fundo |
| Teste | Ren'Py | Verificação final |

### 4.3 — Checklist de Qualidade

- [ ] Resolução correta (1920x1080 ou 1080x1920)
- [ ] Formato correto (PNG com transparência quando necessário)
- [ ] Perfil de cor sRGB
- [ ] Sem artefatos de compressão
- [ ] Glitches visíveis e clicáveis (para fragmentos)
- [ ] Consistência de estilo com outros assets
- [ ] Testado no Ren'Py

---

## 5. VARIAÇÕES NECESSÁRIAS

### 5.1 — Elena Vane (Mínimo 6 variações)

1. **costas_neutro** — Pose inicial, de costas
2. **costas_glitch** — Mesma pose com glitches sutis
3. **frente_sedutor** — Olhar sedutor
4. **frente_vulneravel** — Expressão vulnerável
5. **sentada** — Sentada na cama
6. **glitches** — Versão com glitches massivos

### 5.2 — Kaelith (Mínimo 3 variações)

1. **secretaria** — Forma humanoid
2. **nevoa** — Forma abstrata
3. **manipuladora** — Forma corrompida

### 5.3 — Proxy (Mínimo 3 variações)

1. **terminal_costas** — No terminal, de costas
2. **reflexo** — Reflexo na tela
3. **militar** — Uniforme militar (flashback)

---

## 6. OTIMIZAÇÃO PARA REN'PY

### 6.1 — Tamanho dos Arquivos

| Tipo | Tamanho Máximo | Compressão |
|------|----------------|------------|
| Backgrounds | 2 MB | PNG otimizado |
| Personagens | 1 MB | PNG com transparência |
| UI | 500 KB | PNG otimizado |
| Glitches | 200 KB | PNG com poucas cores |

### 6.2 — Dicas de Otimização

1. **Reduzir cores**: Usar poucas cores quando possível
2. **Compressão PNG**: Usar TinyPNG ou similar
3. **Evitar transparência desnecessária**: Usar fundo preto + blend mode
4. **Texturas**: Reutilizar texturas quando possível
5. **Spritesheets**: Agrupar sprites pequenos em spritesheets

### 6.3 — Estrutura de Pastas no Ren'Py

```
game/
├── images/
│   ├── backgrounds/
│   │   ├── bg_quarto_dante_normal.png
│   │   ├── bg_quarto_dante_corrompido.png
│   │   └── bg_terminal_proxy.png
│   ├── characters/
│   │   ├── elena/
│   │   │   ├── elena_costas_neutro.png
│   │   │   ├── elena_frente_sedutor.png
│   │   │   └── elena_glitches.png
│   │   ├── kaelith/
│   │   │   ├── kaelith_secretaria.png
│   │   │   └── kaelith_nevoa.png
│   │   └── proxy/
│   │       ├── proxy_terminal.png
│   │       └── proxy_reflexo.png
│   ├── ui/
│   │   ├── ui_textbox.png
│   │   ├── ui_botao.png
│   │   └── ui_barra_sincronia.png
│   ├── glitches/
│   │   ├── glitch_codigo.png
│   │   └── glitch_colapso.png
│   └── loading/
│       ├── loading_1.png
│       └── loading_2.png
```

---

## 7. CRONOGRAMA DE PRODUÇÃO

| Semana | Entregável | Quantidade |
|--------|------------|------------|
| 1 | Backgrounds principais | 5 |
| 2 | Elena Vane (6 variações) | 6 |
| 3 | Kaelith + Proxy | 6 |
| 4 | UI e Glitches | 10 |
| 5 | Loading screens + Arte promo | 8 |
| **Total** | | **35 assets** |

---

*Especificações geradas em 19/06/2026 para o projeto Simulacrum Protocol.*
