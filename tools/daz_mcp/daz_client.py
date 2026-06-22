"""
Daz Studio MCP Client
Envia comandos para o Daz Studio via arquivos.
Uso: python daz_client.py [comando] [argumentos]
"""

import os
import sys
import time
import subprocess

# Configurações
COMMAND_FILE = r"C:\simulacrum_protocol\tools\daz_mcp\command.txt"
RESULT_FILE = r"C:\simulacrum_protocol\tools\daz_mcp\result.txt"
SCRIPT_FILE = r"C:\simulacrum_protocol\tools\daz_mcp\mcp_bridge_v5.dsa"

def send_command(command):
    """Envia um comando para o Daz Studio."""
    # Remove arquivo de resultado anterior
    if os.path.exists(RESULT_FILE):
        os.remove(RESULT_FILE)
    
    # Escreve o comando
    with open(COMMAND_FILE, 'w', encoding='ascii') as f:
        f.write(command)
    
    print(f"Comando enviado: {command}")
    print("Aguardando resultado...")
    
    # Aguarda o resultado (máximo 30 segundos)
    for i in range(300):
        time.sleep(0.1)
        if os.path.exists(RESULT_FILE):
            with open(RESULT_FILE, 'r', encoding='utf-8') as f:
                result = f.read()
            os.remove(RESULT_FILE)
            return result
    
    return "Timeout: Nenhum resultado recebido"

def run_script():
    """Executa o script no Daz Studio."""
    # Tenta via command line
    daz_path = r"C:\Program Files\DAZ 3D\DAZStudio6\DAZStudio.exe"
    cmd = f'"{daz_path}" --script "{SCRIPT_FILE}"'
    
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, timeout=10)
        return result.returncode == 0
    except:
        return False

def main():
    if len(sys.argv) < 2:
        print("Uso: python daz_client.py [comando] [argumentos]")
        print()
        print("Comandos:")
        print("  status          - Verifica status do Daz")
        print("  info            - Informações da cena")
        print("  clear           - Limpa a cena")
        print("  camera [x y z]  - Configura câmera")
        print("  light [tipo] [int] - Cria luz")
        print("  render [path] [w] [h] - Renderiza cena")
        print("  export [path]   - Exporta cena")
        print("  list [tipo]     - Lista conteúdo")
        print("  help            - Lista comandos")
        return
    
    command = " ".join(sys.argv[1:])
    
    # Envia o comando
    result = send_command(command)
    print(f"\nResultado:\n{result}")

if __name__ == "__main__":
    main()
