"""
Daz Studio MCP - Automação Completa
Envia comandos e executa scripts automaticamente
"""

import os
import sys
import time
import ctypes
import pyautogui

# Configurações
COMMAND_FILE = r"C:\simulacrum_protocol\tools\daz_mcp\command.txt"
RESULT_FILE = r"C:\simulacrum_protocol\tools\daz_mcp\result.txt"
DAZ_WINDOW_TITLE = "DAZ Studio 6"

def find_daz_window():
    """Encontra a janela do Daz Studio."""
    user32 = ctypes.windll.user32
    hwnd = user32.FindWindowW(None, DAZ_WINDOW_TITLE)
    return hwnd

def activate_daz():
    """Ativa a janela do Daz Studio."""
    hwnd = find_daz_window()
    if hwnd:
        ctypes.windll.user32.SetForegroundWindow(hwnd)
        time.sleep(0.3)
        return True
    return False

def send_command(command):
    """Envia um comando para o arquivo."""
    with open(COMMAND_FILE, 'w', encoding='ascii') as f:
        f.write(command)

def read_result(timeout=10):
    """Lê o resultado do arquivo."""
    for i in range(int(timeout * 10)):
        time.sleep(0.1)
        if os.path.exists(RESULT_FILE):
            try:
                with open(RESULT_FILE, 'rb') as f:
                    raw = f.read()
                # Remove BOM if present
                if raw.startswith(b'\xef\xbb\xbf'):
                    raw = raw[3:]
                result = raw.decode('utf-8', errors='replace').strip()
            except:
                result = "Erro ao ler resultado"
            try:
                os.remove(RESULT_FILE)
            except:
                pass
            return result
    return "Timeout"

def execute_script():
    """Executa o script atual no Daz Studio."""
    if not activate_daz():
        return False
    
    # Pressiona F5 para executar script
    pyautogui.press('f5')
    time.sleep(0.5)
    return True

def run_command(command, script_name="mcp_bridge_v6"):
    """Executa um comando completo."""
    # Remove resultado anterior
    if os.path.exists(RESULT_FILE):
        try:
            os.remove(RESULT_FILE)
        except:
            pass
    
    # Envia comando
    send_command(command)
    print(f"Comando: {command}")
    
    # Executa script
    if execute_script():
        # Aguarda resultado
        result = read_result(timeout=5)
        return result
    else:
        return "Erro ao executar"

def main():
    if len(sys.argv) < 2:
        print("Uso: python daz_auto.py [comando] [argumentos]")
        print()
        print("Comandos:")
        print("  status          - Verifica status")
        print("  info            - Informações da cena")
        print("  camera [x y z]  - Configura câmera")
        print("  test [msg]      - Teste de comunicação")
        print("  help            - Lista comandos")
        return
    
    command = " ".join(sys.argv[1:])
    result = run_command(command)
    # Encode safe print
    safe = result.encode('ascii', errors='replace').decode('ascii')
    print(f"\nResultado: {safe}")

if __name__ == "__main__":
    main()
