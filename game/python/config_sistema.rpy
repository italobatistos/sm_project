## Sistema de Configurações
## Gerencia opções e preferências do jogador

init python:
    import json
    import os
    
    class ConfiguracoesJogo:
        """Gerencia configurações do jogo"""
        
        def __init__(self):
            self.arquivo_config = "config.json"
            
            # Configurações padrão
            self.config = {
                # Áudio
                "volume_musica": 0.7,
                "volume_sfx": 0.7,
                "volume_voz": 0.7,
                "volume_ambiente": 0.5,
                
                # Vídeo
                "tela_cheia": False,
                "resolucao": [1920, 1080],
                "fps": 60,
                
                # Texto
                "velocidade_texto": 50,
                "auto_speed": 30,
                "skip_unseen": False,
                
                # Idioma
                "idioma": "portuguese",
                
                # Gameplay
                "difficulty": "normal",
                "show_tips": True,
                "show_hud": True,
                
                # Acessibilidade
                "high_contrast": False,
                "large_text": False,
                "screen_reader": False
            }
            
            self._carregar()
        
        def _carregar(self):
            """Carrega configurações do disco"""
            if os.path.exists(self.arquivo_config):
                try:
                    with open(self.arquivo_config, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        self.config.update(data)
                except Exception:
                    pass
        
        def _salvar(self):
            """Salva configurações no disco"""
            try:
                with open(self.arquivo_config, "w", encoding="utf-8") as f:
                    json.dump(self.config, f, ensure_ascii=False, indent=2)
            except Exception:
                pass
        
        def get(self, chave, padrao=None):
            """Retorna uma configuração"""
            return self.config.get(chave, padrao)
        
        def set(self, chave, valor):
            """Define uma configuração"""
            self.config[chave] = valor
            self._salvar()
        
        # Métodos específicos
        def get_volume_musica(self):
            return self.config["volume_musica"]
        
        def set_volume_musica(self, valor):
            self.config["volume_musica"] = max(0.0, min(1.0, valor))
            self._salvar()
        
        def get_volume_sfx(self):
            return self.config["volume_sfx"]
        
        def set_volume_sfx(self, valor):
            self.config["volume_sfx"] = max(0.0, min(1.0, valor))
            self._salvar()
        
        def get_velocidade_texto(self):
            return self.config["velocidade_texto"]
        
        def set_velocidade_texto(self, valor):
            self.config["velocidade_texto"] = max(0, min(100, valor))
            self._salvar()
        
        def get_idioma(self):
            return self.config["idioma"]
        
        def set_idioma(self, idioma):
            self.config["idioma"] = idioma
            self._salvar()
        
        def is_tela_cheia(self):
            return self.config["tela_cheia"]
        
        def toggle_tela_cheia(self):
            self.config["tela_cheia"] = not self.config["tela_cheia"]
            self._salvar()
        
        def is_high_contrast(self):
            return self.config["high_contrast"]
        
        def toggle_high_contrast(self):
            self.config["high_contrast"] = not self.config["high_contrast"]
            self._salvar()
        
        def is_large_text(self):
            return self.config["large_text"]
        
        def toggle_large_text(self):
            self.config["large_text"] = not self.config["large_text"]
            self._salvar()
        
        def to_dict(self):
            """Converte para dicionário"""
            return self.config.copy()
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            c = cls()
            c.config.update(data)
            return c
    
    # Instância global
    configuracoes = ConfiguracoesJogo()
