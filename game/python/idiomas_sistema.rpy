## Configuração de Idiomas
## Suporte a PT-BR, EN, ES

init python:
    ## Idiomas disponíveis
    IDIOMAS_DISPONIVEIS = {
        "portuguese": {
            "nome": "Português (BR)",
            "codigo": "pt_BR",
            "diretorio": "tl/portuguese"
        },
        "english": {
            "nome": "English",
            "codigo": "en_US",
            "diretorio": "tl/english"
        },
        "spanish": {
            "nome": "Español",
            "codigo": "es_ES",
            "diretorio": "tl/spanish"
        }
    }
    
    ## Idioma padrão
    IDIOMA_PADRAO = "portuguese"
    
    class GerenciadorIdiomas:
        """Gerencia idiomas do jogo"""
        
        def __init__(self):
            self.idioma_atual = IDIOMA_PADRAO
            self.idiomas = IDIOMAS_DISPONIVEIS
        
        def get_idioma_atual(self):
            """Retorna idioma atual"""
            return self.idioma_atual
        
        def set_idioma(self, idioma):
            """Define idioma atual"""
            if idioma in self.idiomas:
                self.idioma_atual = idioma
                return True
            return False
        
        def get_info_idioma(self, idioma=None):
            """Retorna informações do idioma"""
            if idioma is None:
                idioma = self.idioma_atual
            return self.idiomas.get(idioma, {})
        
        def get_nome_idioma(self, idioma=None):
            """Retorna nome do idioma"""
            info = self.get_info_idioma(idioma)
            return info.get("nome", "Desconhecido")
        
        def get_codigo_idioma(self, idioma=None):
            """Retorna código do idioma"""
            info = self.get_info_idioma(idioma)
            return info.get("codigo", "pt_BR")
        
        def get_diretorio_idioma(self, idioma=None):
            """Retorna diretório de tradução"""
            info = self.get_info_idioma(idioma)
            return info.get("diretorio", "tl/portuguese")
        
        def get_idiomas_disponiveis(self):
            """Retorna lista de idiomas disponíveis"""
            return list(self.idiomas.keys())
        
        def get_nomes_idiomas(self):
            """Retorna nomes dos idiomas"""
            return {k: v["nome"] for k, v in self.idiomas.items()}
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "idioma_atual": self.idioma_atual
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            g = cls()
            g.idioma_atual = data.get("idioma_atual", IDIOMA_PADRAO)
            return g
    
    # Instância global
    gerenciador_idiomas = GerenciadorIdiomas()
    
    ## Funções de tradução
    def traduzir(texto, idioma=None):
        """Retorna texto traduzido"""
        # O Ren'Py já gerencia traduções automaticamente
        # Esta função é para uso em código Python
        return texto
    
    def get_texto_interface(chave, idioma=None):
        """Retorna texto da interface"""
        # Mapeamento de chaves para textos
        textos = {
            "portuguese": {
                "iniciar": "Iniciar Jogo",
                "continuar": "Continuar",
                "opcoes": "Opções",
                "sair": "Sair",
                "salvar": "Salvar",
                "carregar": "Carregar",
                "voltar": "Voltar",
                "fechar": "Fechar",
                "menu_principal": "Menu Principal",
                "novo_jogo": "Novo Jogo"
            },
            "english": {
                "iniciar": "Start Game",
                "continuar": "Continue",
                "opcoes": "Options",
                "sair": "Exit",
                "salvar": "Save",
                "carregar": "Load",
                "voltar": "Back",
                "fechar": "Close",
                "menu_principal": "Main Menu",
                "novo_jogo": "New Game"
            },
            "spanish": {
                "iniciar": "Iniciar Juego",
                "continuar": "Continuar",
                "opcoes": "Opciones",
                "sair": "Salir",
                "salvar": "Guardar",
                "carregar": "Cargar",
                "voltar": "Volver",
                "fechar": "Cerrar",
                "menu_principal": "Menú Principal",
                "novo_jogo": "Nuevo Juego"
            }
        }
        
        if idioma is None:
            idioma = gerenciador_idiomas.get_idioma_atual()
        
        idioma_textos = textos.get(idioma, textos["portuguese"])
        return idioma_textos.get(chave, chave)
