"""
Daz Studio MCP - Automação Completa v2
Controle total do Daz Studio via comandos
"""

import os
import sys
import time
import ctypes
import pyautogui

COMMAND_FILE = r"C:\simulacrum_protocol\tools\daz_mcp\command.txt"
RESULT_FILE = r"C:\simulacrum_protocol\tools\daz_mcp\result.txt"
DAZ_WINDOW_TITLE = "DAZ Studio 6"

def find_daz():
    user32 = ctypes.windll.user32
    return user32.FindWindowW(None, DAZ_WINDOW_TITLE)

def activate_daz():
    hwnd = find_daz()
    if hwnd:
        ctypes.windll.user32.SetForegroundWindow(hwnd)
        time.sleep(0.3)
        return True
    return False

def send_command(command):
    with open(COMMAND_FILE, 'w', encoding='ascii', errors='replace') as f:
        f.write(command)

def read_result(timeout=10):
    for i in range(int(timeout * 10)):
        time.sleep(0.1)
        if os.path.exists(RESULT_FILE):
            try:
                with open(RESULT_FILE, 'rb') as f:
                    raw = f.read()
                if raw.startswith(b'\xef\xbb\xbf'):
                    raw = raw[3:]
                result = raw.decode('utf-8', errors='replace').strip()
            except:
                result = "Erro ao ler"
            try:
                os.remove(RESULT_FILE)
            except:
                pass
            return result
    return "Timeout"

def execute_script():
    if not activate_daz():
        return False
    pyautogui.press('f5')
    time.sleep(0.5)
    return True

def run_command(command):
    if os.path.exists(RESULT_FILE):
        try: os.remove(RESULT_FILE)
        except: pass
    
    send_command(command)
    
    if execute_script():
        return read_result(timeout=5)
    return "Erro ao executar"

def safe_print(text):
    try:
        print(text)
    except:
        print(text.encode('ascii', errors='replace').decode('ascii'))

def demo():
    """Demonstração completa do MCP."""
    safe_print("=" * 50)
    safe_print("  DEMONSTRAÇÃO DAZ STUDIO MCP")
    safe_print("=" * 50)
    
    # 1. Status
    safe_print("\n[1/5] Verificando status...")
    r = run_command("status")
    safe_print(f"  Resultado: {r}")
    time.sleep(0.5)
    
    # 2. Info da cena
    safe_print("\n[2/5] Informações da cena...")
    r = run_command("info")
    safe_print(f"  Resultado: {r}")
    time.sleep(0.5)
    
    # 3. Câmera
    safe_print("\n[3/5] Configurando câmera...")
    r = run_command("camera 2 1.5 4")
    safe_print(f"  Resultado: {r}")
    time.sleep(0.5)
    
    # 4. Luz
    safe_print("\n[4/5] Configurando iluminação...")
    r = run_command("light distant 0.8")
    safe_print(f"  Resultado: {r}")
    time.sleep(0.5)
    
    # 5. Cena
    safe_print("\n[5/5] Informações da cena...")
    r = run_command("scene")
    safe_print(f"  Resultado: {r}")
    
    safe_print("\n" + "=" * 50)
    safe_print("  DEMONSTRAÇÃO CONCLUÍDA")
    safe_print("=" * 50)
    safe_print("\nComandos disponíveis:")
    safe_print("  status    - Verifica status do Daz")
    safe_print("  info      - Informações gerais")
    safe_print("  scene     - Detalhes da cena")
    safe_print("  camera X Y Z - Configura câmera")
    safe_print("  light TIPO INT - Configura luz")
    safe_print("  render PATH W H - Renderiza cena")
    safe_print("  export PATH - Exporta cena DUF")
    safe_print("  list TIPO - Lista conteúdo")
    safe_print("  clear     - Limpa cena")
    safe_print("  test MSG  - Teste de comunicação")
    safe_print("  help      - Lista comandos")

def main():
    if len(sys.argv) < 2:
        safe_print("Uso: python daz_auto_v2.py [comando] [argumentos]")
        safe_print("\nComandos:")
        safe_print("  demo          - Demonstração completa")
        safe_print("  status        - Verifica status")
        safe_print("  info          - Informações gerais")
        safe_print("  scene         - Detalhes da cena")
        safe_print("  camera X Y Z  - Configura câmera")
        safe_print("  light TIPO INT - Configura luz")
        safe_print("  render PATH W H - Renderiza")
        safe_print("  export PATH   - Exporta DUF")
        safe_print("  list TIPO     - Lista conteúdo")
        safe_print("  clear         - Info da cena")
        safe_print("  test MSG      - Teste")
        safe_print("  help          - Ajuda")
        return
    
    if sys.argv[1] == "demo":
        demo()
        return
    
    command = " ".join(sys.argv[1:])
    result = run_command(command)
    safe_print(f"Resultado: {result}")

if __name__ == "__main__":
    main()
