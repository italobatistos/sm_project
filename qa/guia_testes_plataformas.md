# Guia de Testes por Plataforma

---

## WINDOWS

### Requisitos
- Windows 10 ou 11
- 4GB RAM mínimo
- GPU com suporte a OpenGL 2.0+
- 500MB de espaço livre

### Configurações de Teste
- **Resolução:** 1920x1080
- **Modo:** Janela e Tela Cheia
- **VSync:** Ligado

### Comandos Úteis
```bash
# Iniciar jogo
renpy.exe simulacrum_protocol

# Modo debug
renpy.exe --debug simulacrum_protocol

# Console
Shift+O (durante o jogo)
```

### Problemas Comuns
- **Áudio não toca:** Verificar drivers de áudio
- **Lento:** Fechar outros programas, verificar GPU
- **Crash ao salvar:** Verificar permissões de escrita

### Checklist Windows
- [ ] Jogo inicia
- [ ] Áudio funciona
- [ ] Save/Load funciona
- [ ] Tela cheia funciona
- [ ] Resoluções funcionam
- [ ] Performance OK

---

## macOS

### Requisitos
- macOS 12 (Monterey) ou superior
- 4GB RAM mínimo
- GPU com suporte a Metal
- 500MB de espaço livre

### Configurações de Teste
- **Resolução:** 1920x1080 (ou Retina)
- **Modo:** Janela e Tela Cheia
- **VSync:** Ligado

### Comandos Úteis
```bash
# Iniciar jogo
./SimulacrumProtocol.app/Contents/MacOS/SimulacrumProtocol

# Modo debug
./SimulacrumProtocol.app/Contents/MacOS/SimulacrumProtocol --debug
```

### Problemas Comuns
- **Permissões:** Verificar preferências de segurança
- **Retina:** Testar em resolução nativa
- **Gatekeeper:** Pode bloquear初次 execução

### Checklist macOS
- [ ] Jogo inicia
- [ ] Áudio funciona
- [ ] Save/Load funciona
- [ ] Tela cheia funciona
- [ ] Retina funciona
- [ ] Performance OK

---

## LINUX

### Requisitos
- Ubuntu 20.04+ ou equivalente
- 4GB RAM mínimo
- GPU com suporte a OpenGL 2.0+
- 500MB de espaço livre
- Bibliotecas: SDL2, ffmpeg

### Configurações de Teste
- **Resolução:** 1920x1080
- **Modo:** Janela e Tela Cheia
- **VSync:** Ligado

### Comandos Úteis
```bash
# Iniciar jogo
./SimulacrumProtocol

# Modo debug
./SimulacrumProtocol --debug

# Instalar dependências
sudo apt-get install libsdl2-2.0-0 libsdl2-image-2.0-0
```

### Problemas Comuns
- **Bibliotecas faltando:** Instalar SDL2
- **Áudio:** Verificar PulseAudio/ALSA
- **Drivers GPU:** Atualizar para suporte OpenGL

### Checklist Linux
- [ ] Jogo inicia
- [ ] Áudio funciona
- [ ] Save/Load funciona
- [ ] Tela cheia funciona
- [ ] Dependências instaladas
- [ ] Performance OK

---

## COMPARAÇÃO ENTRE PLATAFORMAS

| Funcionalidade | Windows | macOS | Linux |
|----------------|---------|-------|-------|
| Save/Load | ✅ | ✅ | ✅ |
| Áudio | ✅ | ✅ | ✅ |
| Tela Cheia | ✅ | ✅ | ✅ |
| Multi-idioma | ✅ | ✅ | ✅ |
| Performance | ✅ | ✅ | ✅ |
| Mobile | ❌ | ❌ | ❌ |

---

## TESTE AUTOMATIZADO (FUTURO)

### Ferramentas
- **Ren'Py Test Framework**: Testes automatizados
- **Pytest**: Testes Python
- **GitHub Actions**: CI/CD

### Exemplo de Teste
```python
# test_game.py
def test_start_game():
    renpy.call("start")
    assert renpy.get("sincronia") == 0

def test_collect_fragment():
    renpy.call("fragmento_01")
    assert "01001011" in renpy.get("inventario")
```

---

*Guia de testes por plataforma criado em 19/06/2026.*
