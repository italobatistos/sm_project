"""
Daz Studio MCP Server
Permite controlar o Daz Studio via comandos de texto.
"""

import json
import os
import subprocess
import time
from pathlib import Path

# Configurações
DAZ_STUDIO_PATH = r"C:\Program Files\DAZ 3D\DAZStudio6\DAZStudio.exe"
DAZ_SCRIPTS_DIR = Path(os.environ['APPDATA']) / "DAZ 3D" / "Studio6" / "scripts"
TEMP_DIR = Path(os.environ['TEMP']) / "daz_mcp"

# Cria diretório temporário
TEMP_DIR.mkdir(exist_ok=True)


class DazStudioController:
    """Controla o Daz Studio via scripts."""
    
    def __init__(self):
        self.daz_path = DAZ_STUDIO_PATH
        self.scripts_dir = DAZ_SCRIPTS_DIR
        
    def is_running(self):
        """Verifica se o Daz Studio está rodando."""
        try:
            result = subprocess.run(
                ['tasklist', '/FI', 'IMAGENAME eq DAZStudio.exe'],
                capture_output=True, text=True
            )
            return 'DAZStudio.exe' in result.stdout
        except:
            return False
    
    def send_script(self, script_content):
        """Envia um script Daz para ser executado."""
        script_file = TEMP_DIR / "current_script.dsa"
        script_file.write_text(script_content, encoding='utf-8')
        
        # Tenta executar via linha de comando
        cmd = f'"{self.daz_path}" --script "{script_file}"'
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, timeout=30)
            return result.returncode == 0
        except subprocess.TimeoutExpired:
            return True  # Timeout é normal para scripts longos
        except Exception as e:
            return False
    
    def create_character(self, name="Genesis8Female", gender="female"):
        """Cria um personagem na cena."""
        script = f"""
// Daz Script - Criar Personagem
var oScene = App.getScene();
var oRoot = oScene.getRootFigureList()[0];

// Verifica se já existe um personagem
if (oRoot == null) {{
    // Carrega Genesis 8 Female
    var sPath = Content.getPath(["People", "Genesis 8 Female"]);
    App.getImportMgr().importFile(sPath + "/Genesis8Female.duf", false);
}}

App.log("Personagem criado: " + name);
"""
        return self.send_script(script)
    
    def apply_pose(self, pose_name):
        """Aplica uma pose ao personagem."""
        script = f"""
// Daz Script - Aplicar Pose
var oScene = App.getScene();
var oFigures = oScene.getRootFigureList();

if (oFigures.length > 0) {{
    var oFigure = oFigures[0];
    
    // Aplica a pose
    var sPosePath = Content.getPath(["Poses", "Genesis 8 Female"]);
    oFigure.applyPose(sPosePath + "/{pose_name}.duf");
    
    App.log("Pose aplicada: {pose_name}");
}} else {{
    App.log("Nenhum personagem encontrado na cena");
}}
"""
        return self.send_script(script)
    
    def set_camera(self, x=0, y=1.2, z=3, look_at_y=1):
        """Configura a câmera."""
        script = f"""
// Daz Script - Configurar Câmera
var oScene = App.getScene();
var oCamera = oScene.getActiveCamera();

if (oCamera != null) {{
    // Posição da câmera
    oCamera.setWSPos({x}, {y}, {z});
    
    // Ponto de foco
    oCamera.setWSPointAt(new DzVec3(0, {look_at_y}, 0));
    
    App.log("Câmera configurada");
}}
"""
        return self.send_script(script)
    
    def set_light(self, light_type="distant", intensity=1.0, color="#ffffff"):
        """Configura iluminação."""
        script = f"""
// Daz Script - Configurar Iluminação
var oScene = App.getScene();

// Remove luzes existentes
var oLights = oScene.getLightList();
for (var i = oLights.length - 1; i >= 0; i--) {{
    oScene.removeNode(oLights[i]);
}}

// Cria nova luz
var oLight = new Dz{light_type.capitalize()}Light();
oLight.setName("MCP_Light");
oLight.setIntensity({intensity});
oLight.setColor(new DzColor({color}));

oScene.addNode(oLight);

App.log("Iluminação configurada: {light_type}, intensidade: {intensity}");
"""
        return self.send_script(script)
    
    def render_image(self, output_path, width=1920, height=1080):
        """Renderiza a cena atual."""
        script = f"""
// Daz Script - Renderizar Imagem
var oScene = App.getScene();
var oRenderer = App.getRenderMgr().getRenderer("NVIDIA Iray");

if (oRenderer != null) {{
    // Configura resolução
    oRenderer.getImageSize().setWidth({width});
    oRenderer.getImageSize().setHeight({height});
    
    // Renderiza
    oRenderer.render(oScene, "{output_path}");
    
    App.log("Imagem renderizada: {output_path}");
}} else {{
    App.log("Renderer Iray não encontrado");
}}
"""
        return self.send_script(script)
    
    def set_background(self, bg_color="#0a0a1a"):
        """Define cor de fundo."""
        script = f"""
// Daz Script - Definir Fundo
var oScene = App.getScene();
var oBackdrop = oScene.getBackdrop();

if (oBackdrop != null) {{
    oBackdrop.setBackdropColor(new DzColor("{bg_color}"));
    App.log("Fundo definido: {bg_color}");
}}
"""
        return self.send_script(script)
    
    def export_scene(self, export_path):
        """Exporta a cena para DUF."""
        script = f"""
// Daz Script - Exportar Cena
var oScene = App.getScene();
oScene.saveSceneAs("{export_path}");

App.log("Cena exportada: {export_path}");
"""
        return self.send_script(script)
    
    def list_content(self, content_type="poses"):
        """Lista conteúdo disponível."""
        script = f"""
// Daz Script - Listar Conteúdo
var sPath = Content.getPath(["People", "Genesis 8 Female", "{content_type}"]);
var oDir = new DzDir(sPath);

if (oDir.exists()) {{
    var aFiles = oDir.entryList("*.duf");
    for (var i = 0; i < aFiles.length; i++) {{
        App.log(aFiles[i]);
    }}
}}
"""
        # Retorna lista de arquivos
        content_path = self.scripts_dir.parent / "People" / "Genesis 8 Female" / content_type
        if content_path.exists():
            return [f.stem for f in content_path.glob("*.duf")]
        return []


# Instância global do controlador
daz = DazStudioController()


def handle_command(command):
    """Processa comandos do usuário."""
    parts = command.lower().split()
    
    if not parts:
        return "Comando inválido"
    
    action = parts[0]
    
    if action == "status":
        running = daz.is_running()
        return f"Daz Studio: {'Rodando' if running else 'Fechado'}"
    
    elif action == "create":
        name = parts[1] if len(parts) > 1 else "Genesis8Female"
        success = daz.create_character(name)
        return f"Criando personagem: {name}" if success else "Erro ao criar personagem"
    
    elif action == "pose":
        pose = parts[1] if len(parts) > 1 else "default"
        success = daz.apply_pose(pose)
        return f"Aplicando pose: {pose}" if success else "Erro ao aplicar pose"
    
    elif action == "camera":
        x = float(parts[1]) if len(parts) > 1 else 0
        y = float(parts[2]) if len(parts) > 2 else 1.2
        z = float(parts[3]) if len(parts) > 3 else 3
        success = daz.set_camera(x, y, z)
        return "Câmera configurada" if success else "Erro ao configurar câmera"
    
    elif action == "light":
        light_type = parts[1] if len(parts) > 1 else "distant"
        intensity = float(parts[2]) if len(parts) > 2 else 1.0
        success = daz.set_light(light_type, intensity)
        return f"Luz configurada: {light_type}" if success else "Erro ao configurar luz"
    
    elif action == "render":
        output = parts[1] if len(parts) > 1 else str(TEMP_DIR / "render.png")
        width = int(parts[2]) if len(parts) > 2 else 1920
        height = int(parts[3]) if len(parts) > 3 else 1080
        success = daz.render_image(output, width, height)
        return f"Renderizando: {output}" if success else "Erro ao renderizar"
    
    elif action == "export":
        path = parts[1] if len(parts) > 1 else str(TEMP_DIR / "scene.duf")
        success = daz.export_scene(path)
        return f"Exportando: {path}" if success else "Erro ao exportar"
    
    elif action == "list":
        content_type = parts[1] if len(parts) > 1 else "poses"
        items = daz.list_content(content_type)
        return f"Conteúdo disponível ({len(items)} itens): {', '.join(items[:10])}"
    
    elif action == "help":
        return """
Comandos disponíveis:
  status          - Verifica se o Daz Studio está rodando
  create [nome]   - Cria um personagem
  pose [nome]     - Aplica uma pose
  camera [x y z]  - Configura a câmera
  light [tipo] [intensidade] - Configura iluminação
  render [caminho] [largura] [altura] - Renderiza a cena
  export [caminho] - Exporta a cena
  list [tipo]     - Lista conteúdo disponível
  help            - Mostra esta ajuda
"""
    
    else:
        return f"Comando desconhecido: {action}. Digite 'help' para ver os comandos."


if __name__ == "__main__":
    print("Daz Studio MCP Server")
    print("Digite 'help' para ver os comandos disponíveis")
    print("-" * 50)
    
    while True:
        try:
            cmd = input("\nDaz> ").strip()
            if cmd.lower() in ['exit', 'quit', 'sair']:
                break
            result = handle_command(cmd)
            print(result)
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"Erro: {e}")
    
    print("Saindo...")
