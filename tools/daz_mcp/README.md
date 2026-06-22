# Daz Studio MCP - Controle Completo

## Como usar

### Passo 1: Abrir o Daz Studio
1. Abra o **Daz Studio 6**
2. Vá em **Scripts → mcp_bridge_v5**
3. Clique em **Execute**

### Passo 2: Enviar comandos

#### Via Batch (mais fácil):
```cmd
C:\simulacrum_protocol\tools\daz_mcp\daz.bat status
C:\simulacrum_protocol\tools\daz_mcp\daz.bat info
C:\simulacrum_protocol\tools\daz_mcp\daz.bat camera 0 1.2 3
C:\simulacrum_protocol\tools\daz_mcp\daz.bat light point 0.8
C:\simulacrum_protocol\tools\daz_mcp\daz.bat render "C:\output\render.png" 1920 1080
```

#### Via Python:
```bash
python daz_client.py status
python daz_client.py camera 0 1.2 3
python daz_client.py light point 0.8
```

#### Via PowerShell:
```powershell
"status" | Out-File "C:\simulacrum_protocol\tools\daz_mcp\command.txt" -Encoding ascii -NoNewline
```

## Comandos disponíveis

| Comando | Descrição | Exemplo |
|---------|-----------|---------|
| `status` | Verifica status | `daz.bat status` |
| `info` | Informações da cena | `daz.bat info` |
| `clear` | Limpa a cena | `daz.bat clear` |
| `camera` | Configura câmera | `daz.bat camera 0 1.2 3` |
| `light` | Cria luz | `daz.bat light point 0.8` |
| `render` | Renderiza cena | `daz.bat render "C:\img.png" 1920 1080` |
| `export` | Exporta cena DUF | `daz.bat export "C:\scene.duf"` |
| `list` | Lista conteúdo | `daz.bat list people` |
| `help` | Lista comandos | `daz.bat help` |

## Fluxo de trabalho para o jogo

1. **Criar cena:**
   ```cmd
   daz.bat clear
   daz.bat camera 0 1.2 3
   daz.bat light distant 1.0
   ```

2. **Renderizar para o jogo:**
   ```cmd
   daz.bat render "C:\simulacrum_protocol\game\images\elena\elena_pose_01.png" 1920 1080
   ```

3. **Exportar cena:**
   ```cmd
   daz.bat export "C:\simulacrum_protocol\tools\daz_mcp\scenes\elena_pose_01.duf"
   ```

## Arquivos

| Arquivo | Descrição |
|---------|-----------|
| `mcp_bridge_v5.dsa` | Script principal (copiar para Daz Studio) |
| `daz.bat` | Wrapper batch para comandos rápidos |
| `daz_client.py` | Cliente Python |
| `command.txt` | Arquivo de comandos (temporário) |
| `result.txt` | Arquivo de resultados (temporário) |

## Pré-requisitos

- Daz Studio 6 instalado
- Script `mcp_bridge_v5.dsa` copiado para a pasta de scripts do Daz
- Script executado no Daz Studio (Scripts → mcp_bridge_v5 → Execute)
