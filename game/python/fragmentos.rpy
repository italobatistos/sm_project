## Sistema de Fragmentos Binários

init python:
    class FragmentoBinario:
        """Representa um fragmento binário coletável no jogo"""
        
        def __init__(self, codigo, raridade, revela, descricao=""):
            self.codigo = codigo          # ex: "01001011"
            self.raridade = raridade      # comum, raro, lendário
            self.revela = revela          # tipo de conteúdo desbloqueado
            self.descricao = descricao    # descrição do fragmento
            self.coletado = False         # se já foi coletado
            self.momento = None           # timestamp da cena onde foi encontrado
            self.posicao = (0, 0)         # posição na tela onde aparece
        
        def coletar(self):
            """Marca o fragmento como coletado"""
            self.coletado = True
            return self
        
        def to_dict(self):
            """Converte para dicionário (para save/load)"""
            return {
                "codigo": self.codigo,
                "raridade": self.raridade,
                "revela": self.revela,
                "descricao": self.descricao,
                "coletado": self.coletado,
                "momento": self.momento,
                "posicao": self.posicao
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria fragmento a partir de dicionário"""
            f = cls(data["codigo"], data["raridade"], data["revela"], data["descricao"])
            f.coletado = data["coletado"]
            f.momento = data["momento"]
            f.posicao = tuple(data["posicao"])
            return f
    
    class InventarioFragmentos:
        """Gerencia o inventário de fragmentos do jogador"""
        
        def __init__(self):
            self.fragmentos = []
        
        def adicionar(self, fragmento):
            """Adiciona um fragmento ao inventário"""
            if not self.possui(fragmento.codigo):
                self.fragmentos.append(fragmento)
                return True
            return False
        
        def possui(self, codigo):
            """Verifica se o jogador possui um fragmento"""
            return any(f.codigo == codigo for f in self.fragmentos)
        
        def get_por_raridade(self, raridade):
            """Retorna fragmentos de uma raridade específica"""
            return [f for f in self.fragmentos if f.raridade == raridade]
        
        def get_total(self):
            """Retorna o total de fragmentos coletados"""
            return len(self.fragmentos)
        
        def get_por_tipo(self, revela):
            """Retorna fragmentos que revelam um tipo específico"""
            return [f for f in self.fragmentos if f.revela == revela]
        
        def to_dict(self):
            """Converte para dicionário"""
            return [f.to_dict() for f in self.fragmentos]
        
        @classmethod
        def from_dict(cls, data):
            """Cria inventário a partir de dicionário"""
            inv = cls()
            inv.fragmentos = [FragmentoBinario.from_dict(d) for d in data]
            return inv
    
    class GerenciadorGlitches:
        """Gerencia os glitches visíveis na tela"""
        
        def __init__(self):
            self.glitches_ativos = []
            self.tempo_janela = 5.0  # segundos para clicar
        
        def gerar_glitch(self, posicao, tipo="comum"):
            """Gera um novo glitch na posição especificada"""
            glitch = {
                "posicao": posicao,
                "tipo": tipo,
                "ativo": True,
                "tempo_restante": self.tempo_janela
            }
            self.glitches_ativos.append(glitch)
            return glitch
        
        def verificar_clique(self, posicao_clicada, tolerancia=50):
            """Verifica se o clique acertou um glitch"""
            for glitch in self.glitches_ativos:
                if glitch["ativo"]:
                    dx = abs(glitch["posicao"][0] - posicao_clicada[0])
                    dy = abs(glitch["posicao"][1] - posicao_clicada[1])
                    if dx <= tolerancia and dy <= tolerancia:
                        glitch["ativo"] = False
                        return glitch
            return None
        
        def atualizar(self, dt):
            """Atualiza o tempo dos glitches"""
            for glitch in self.glitches_ativos:
                if glitch["ativo"]:
                    glitch["tempo_restante"] -= dt
                    if glitch["tempo_restante"] <= 0:
                        glitch["ativo"] = False
        
        def limpar(self):
            """Remove todos os glitches"""
            self.glitches_ativos = []
    
    # Instâncias globais
    inventario_fragmentos = InventarioFragmentos()
    gerenciador_glitches = GerenciadorGlitches()
    
    # Fragmentos do Fragmento 01
    fragmentos_01 = [
        FragmentoBinario("01001011", "comum", "lore", "Código de Dante"),
        FragmentoBinario("10110100", "comum", "adulto", "Ângulo extra - costas"),
        FragmentoBinario("00101110", "comum", "lore", "Documento financeiro"),
        FragmentoBinario("11001010", "raro", "adulto", "Fetiche oculto - pés"),
        FragmentoBinario("01110010", "raro", "lore", "Email suspeito"),
        FragmentoBinario("10001101", "raro", "adulto", "Ângulo extra - detalhe"),
        FragmentoBinario("00110101", "raro", "lore", "Registro médico"),
        FragmentoBinario("11010011", "lendario", "chave_mestra", "Código de Kaelith - parte 1"),
        FragmentoBinario("01011010", "lendario", "adulto", "Cena completa alternativa"),
        FragmentoBinario("10100101", "lendario", "lore", "Verdade sobre Dante"),
        FragmentoBinario("01101001", "comum", "lore", "Foto antiga"),
        FragmentoBinario("10010110", "comum", "adulto", "Pose alternativa"),
        FragmentoBinario("00011101", "raro", "lore", "Gravação de áudio"),
        FragmentoBinario("11100010", "raro", "adulto", "Cena expandida"),
        FragmentoBinario("01000111", "lendario", "chave_mestra", "Código de Kaelith - parte 2"),
    ]
