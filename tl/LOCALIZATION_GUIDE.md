## Documentação de Localização
## Guia para tradutores

---

## ESTRUTURA DE TRADUÇÃO

### Diretórios
```
tl/
├── portuguese/
│   └── script.rpym    # Tradução PT-BR
├── english/
│   └── script.rpym    # Tradução EN
└── spanish/
    └── script.rpym    # Tradução ES
```

### Formato dos Arquivos
Cada arquivo `.rpym` contém blocos `translate [idioma]` com todas as strings traduzidas.

---

## REGRAS DE TRADUÇÃO

### 1. Consistência
- Manter o tom de cada personagem
- Kaelith: sarcástica, manipuladora
- Elena: sedutora, misteriosa
- Proxy: investigador, técnico

### 2. Termos Técnicos
| PT-BR | EN | ES |
|-------|----|----|
| Sincronia | Synchrony | Sincronía |
| Fragmentos Binários | Binary Fragments | Fragmentos Binarios |
| Glitch | Glitch | Glitch |
| Simulação | Simulation | Simulación |
| Chave Mestra | Master Key | Llave Maestra |
| Hub/Terminal | Hub/Terminal | Hub/Terminal |
| Calibração | Calibration | Calibración |
| Condutividade Neural | Neural Conductivity | Conductividad Neural |

### 3. Nomes dos Personagens
- **NÃO traduzir** nomes de personagens
- Kaelith → Kaelith (todos os idiomas)
- Elena Vane → Elena Vane
- Dante Vane → Dante Vane
- Proxy → Proxy

### 4. Códigos Binários
- **NÃO traduzir** códigos binários
- 01001011 → 01001011 (todos os idiomas)

### 5. Expressões Idiomáticas
- Adaptar expressões para cada idioma
- Ex: "minha job" → "my job" / "mi trabajo"

---

## TIPOS DE STRINGS

### 1. Diálogos de Personagens
```python
k "Texto do diálogo"
e "Texto do diálogo"
p "Texto do diálogo"
```

### 2. Textos de Interface
```python
"Texto de botão"
"Texto de menu"
```

### 3. Notificações
```python
"Fragmento coletado: [codigo]"
```

### 4. Textos de Sistema
```python
"> Iniciando conexão neural..."
```

---

## VARIÁVEIS DINÂMICAS

### Variáveis que NÃO devem ser traduzidas
- `[sincronia]` — Valor numérico
- `[len(inventario)]` — Contagem
- `[slot.sincronia]` — Valor do slot
- `[slot.fragmentos]` — Contagem do slot
- `[inventario_global.get_total()]` — Total de fragmentos

### Variáveis que devem ser traduzidas
- `[frag.descricao]` — Descrição do fragmento
- `[conquista_info['nome']]` — Nome da conquista
- `[conquista_info['descricao']]` — Descrição da conquista

---

## CHECKLIST DE TRADUÇÃO

### Para cada idioma:
- [ ] Splashscreen
- [ ] Menu principal
- [ ] Ato I — Abertura
- [ ] Hub / Terminal
- [ ] Fragmento 01 — Entrada
- [ ] Calibração 0-25%
- [ ] Calibração 25-50%
- [ ] Calibração 50-75%
- [ ] Calibração 75-100%
- [ ] Clímax & Plot Twist
- [ ] Conversa com Kaelith
- [ ] Inventário
- [ ] Save/Load
- [ ] Opções
- [ ] Notificações
- [ ] Conquistas
- [ ] Estatísticas
- [ ] Arquivo de Lore
- [ ] Interface geral

---

## TESTE DE LOCALIZAÇÃO

### Para cada idioma:
1. Jogar o jogo completo
2. Verificar quebras de layout
3. Verificar textos que não cabem
4. Verificar encoding de caracteres especiais
5. Verificar formatação de números
6. Verificar ordem de palavras

### Caracteres Especiais
- PT-BR: ã, õ, ç, é, ê, á, à, â, ô, û
- EN: é, è, ê, ë, á, à, â
- ES: ñ, ¿, ¡, á, é, í, ó, ú, ü

---

## COMPATIBILIDADE

### Ren'Py
- Arquivos `.rpym` são compilados automaticamente
- Suporte nativo a múltiplos idiomas
- Mudança de idioma via menu de opções

### Encoding
- UTF-8 para todos os arquivos
- Suporte a caracteres especiais

---

*Documentação de localização criada em 19/06/2026.*
