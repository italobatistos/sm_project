## Sistema de Áudio
## Gerencia música, efeitos sonoros e ambiente

init python:
    class GerenciadorAudio:
        """Gerencia áudio do jogo"""
        
        def __init__(self):
            self.volume_musica = 0.7
            self.volume_sfx = 0.7
            self.volume_voz = 0.7
            self.volume_ambiente = 0.5
            self.musica_atual = None
            self.ambiente_atual = None
        
        def set_volume_musica(self, volume):
            """Define volume da música"""
            self.volume_musica = max(0.0, min(1.0, volume))
        
        def set_volume_sfx(self, volume):
            """Define volume dos efeitos"""
            self.volume_sfx = max(0.0, min(1.0, volume))
        
        def set_volume_voz(self, volume):
            """Define volume da voz"""
            self.volume_voz = max(0.0, min(1.0, volume))
        
        def set_volume_ambiente(self, volume):
            """Define volume do ambiente"""
            self.volume_ambiente = max(0.0, min(1.0, volume))
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "volume_musica": self.volume_musica,
                "volume_sfx": self.volume_sfx,
                "volume_voz": self.volume_voz,
                "volume_ambiente": self.volume_ambiente
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            a = cls()
            a.volume_musica = data.get("volume_musica", 0.7)
            a.volume_sfx = data.get("volume_sfx", 0.7)
            a.volume_voz = data.get("volume_voz", 0.7)
            a.volume_ambiente = data.get("volume_ambiente", 0.5)
            return a
    
    # Trilha sonora definida
    TRILHA_SONORA = {
        "menu_principal": "audio/music/menu_principal.ogg",
        "hub_terminal": "audio/music/hub_terminal.ogg",
        "simulacao_estavel": "audio/music/simulacao_estavel.ogg",
        "simulacao_instavel": "audio/music/simulacao_instavel.ogg",
        "simulacao_critica": "audio/music/simulacao_critica.ogg",
        "simulacao_colapso": "audio/music/simulacao_colapso.ogg",
        "cena_intima": "audio/music/cena_intima.ogg",
        "plot_twist": "audio/music/plot_twist.ogg",
        "game_over": "audio/music/game_over.ogg"
    }
    
    # Efeitos sonoros
    EFEITOS_SONOROS = {
        "glitch_detectado": "audio/sfx/glitch_detectado.ogg",
        "glitch_coletado": "audio/sfx/glitch_coletado.ogg",
        "fragmento_coletado": "audio/sfx/fragmento_coletado.ogg",
        "sincronia_aumenta": "audio/sfx/sincronia_aumenta.ogg",
        "sincronia_diminui": "audio/sfx/sincronia_diminui.ogg",
        "fase_muda": "audio/sfx/fase_muda.ogg",
        "colapso": "audio/sfx/colapso.ogg",
        "salvar": "audio/sfx/salvar.ogg",
        "carregar": "audio/sfx/carregar.ogg",
        "notificacao": "audio/sfx/notificacao.ogg"
    }
    
    # Sons ambiente
    SONS_AMBIENTE = {
        "chuva": "audio/ambient/chuva.ogg",
        "vento": "audio/ambient/vento.ogg",
        "circuits": "audio/ambient/circuits.ogg",
        "terminal": "audio/ambient/terminal.ogg",
        "silencio": "audio/ambient/silencio.ogg"
    }
    
    # Instância global
    gerenciador_audio = GerenciadorAudio()
