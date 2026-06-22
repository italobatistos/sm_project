## Sistema de Glitches Visuais
## Gerencia aparição, clique e coleta de glitches

init python:
    import random
    import time
    
    class GlitchVisual:
        """Representa um glitch visual clicável"""
        
        def __init__(self, x, y, tipo="comum", duracao=5.0):
            self.x = x
            self.y = y
            self.tipo = tipo  # comum, raro, lendario
            self.duracao = duracao
            self.tempo_restante = duracao
            self.ativo = True
            self.visivel = False
            self.tamanho = self._get_tamanho()
            self.cor = self._get_cor()
        
        def _get_tamanho(self):
            """Retorna tamanho baseado no tipo"""
            tamanhos = {
                "comum": (50, 50),
                "raro": (70, 70),
                "lendario": (100, 100)
            }
            return tamanhos.get(self.tipo, (50, 50))
        
        def _get_cor(self):
            """Retorna cor baseada no tipo"""
            cores = {
                "comum": "#00d4ff",
                "raro": "#8b00ff",
                "lendario": "#ff3366"
            }
            return cores.get(self.tipo, "#ffffff")
        
        def atualizar(self, dt):
            """Atualiza timer do glitch"""
            if self.ativo:
                self.tempo_restante -= dt
                if self.tempo_restante <= 0:
                    self.ativo = False
                    return False
            return self.ativo
        
        def verificar_clique(self, clique_x, clique_y, tolerancia=60):
            """Verifica se o clique acertou o glitch"""
            if not self.ativo:
                return False
            
            dx = abs(self.x - clique_x)
            dy = abs(self.y - clique_y)
            
            return dx <= tolerancia and dy <= tolerancia
        
        def ocultar(self):
            """Oculta o glitch"""
            self.ativo = False
            self.visivel = False
    
    class GerenciadorGlitches:
        """Gerencia todos os glitches da tela"""
        
        def __init__(self):
            self.glitches = []
            self.glitches_encontrados = []
            self.tempo_spawn = 3.0  # segundos entre spawns
            self.tempo_ultimo_spawn = 0
            self.max_glitches = 5
        
        def spawn_glitch(self, x, y, tipo="comum"):
            """Cria um novo glitch"""
            # Verifica limite
            glitches_ativos = [g for g in self.glitches if g.ativo]
            if len(glitches_ativos) >= self.max_glitches:
                return None
            
            # Calcula duração baseada na Sincronia
            duracao = sistema_sincronia.get_tempo_janela()
            
            # Cria glitch
            glitch = GlitchVisual(x, y, tipo, duracao)
            self.glitches.append(glitch)
            
            return glitch
        
        def spawn_aleatorio(self, tipo="comum"):
            """Cria glitch em posição aleatória"""
            x = random.randint(100, 1800)
            y = random.randint(100, 900)
            return self.spawn_glitch(x, y, tipo)
        
        def verificar_clique(self, clique_x, clique_y):
            """Verifica se algum glitch foi clicado"""
            for glitch in self.glitches:
                if glitch.ativo and glitch.verificar_clique(clique_x, clique_y):
                    glitch.ocultar()
                    self.glitches_encontrados.append(glitch)
                    return glitch
            return None
        
        def atualizar(self, dt):
            """Atualiza todos os glitches"""
            for glitch in self.glitches:
                if glitch.ativo:
                    glitch.atualizar(dt)
        
        def limpar(self):
            """Remove todos os glitches"""
            self.glitches = []
        
        def get_glitches_ativos(self):
            """Retorna glitches ativos"""
            return [g for g in self.glitches if g.ativo]
        
        def get_total_encontrados(self):
            """Retorna total de glitches encontrados"""
            return len(self.glitches_encontrados)
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "glitches_encontrados": [
                    {"x": g.x, "y": g.y, "tipo": g.tipo}
                    for g in self.glitches_encontrados
                ],
                "total": self.get_total_encontrados()
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            g = cls()
            for item in data.get("glitches_encontrados", []):
                glitch = GlitchVisual(item["x"], item["y"], item["tipo"])
                glitch.ativo = False
                g.glitches_encontrados.append(glitch)
            return g
    
    # Instância global
    gerenciador_glitches = GerenciadorGlitches()
