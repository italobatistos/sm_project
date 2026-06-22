## Sistema de Estatísticas
## Rastreia estatísticas do jogador

init python:
    class EstatisticasJogador:
        """Rastreia estatísticas do jogador"""
        
        def __init__(self):
            self.tempo_total_jogo = 0
            self.tempo_simulacao = 0
            self.tempo_hub = 0
            self.total_fragmentos_coletados = 0
            self.total_glitches_encontrados = 0
            self.total_glitches_perdidos = 0
            self.total_escolhas = 0
            self.total_cenas_vistas = 0
            self.max_sincronia_alcancada = 0
            self.total_colapsos = 0
            self.total_saves = 0
            self.total_carregamentos = 0
            self.inicio_primeira_sessao = None
            self.ultima_sessao = None
        
        def registrar_inicio(self):
            """Registra início da sessão"""
            if not self.inicio_primeira_sessao:
                self.inicio_primeira_sessao = datetime.now()
            self.ultima_sessao = datetime.now()
        
        def registrar_tempo(self, segundos):
            """Registra tempo jogado"""
            self.tempo_total_jogo += segundos
        
        def registrar_tempo_simulacao(self, segundos):
            """Registra tempo em simulação"""
            self.tempo_simulacao += segundos
        
        def registrar_tempo_hub(self, segundos):
            """Registra tempo no hub"""
            self.tempo_hub += segundos
        
        def registrar_fragmento_coletado(self):
            """Registra fragmento coletado"""
            self.total_fragmentos_coletados += 1
        
        def registrar_glitch_encontrado(self):
            """Registra glitch encontrado"""
            self.total_glitches_encontrados += 1
        
        def registrar_glitch_perdido(self):
            """Registra glitch perdido"""
            self.total_glitches_perdidos += 1
        
        def registrar_escolha(self):
            """Registra escolha feita"""
            self.total_escolhas += 1
        
        def registrar_cena_vista(self):
            """Registra cena vista"""
            self.total_cenas_vistas += 1
        
        def registrar_sincronia(self, valor):
            """Registra Sincronia alcançada"""
            if valor > self.max_sincronia_alcancada:
                self.max_sincronia_alcancada = valor
        
        def registrar_colapso(self):
            """Registra colapso da simulação"""
            self.total_colapsos += 1
        
        def registrar_save(self):
            """Registra save"""
            self.total_saves += 1
        
        def registrar_load(self):
            """Registra load"""
            self.total_carregamentos += 1
        
        def get_tempo_formatado(self):
            """Retorna tempo formatado"""
            horas = int(self.tempo_total_jogo // 3600)
            minutos = int((self.tempo_total_jogo % 3600) // 60)
            segundos = int(self.tempo_total_jogo % 60)
            
            if horas > 0:
                return f"{horas}h {minutos}m {segundos}s"
            elif minutos > 0:
                return f"{minutos}m {segundos}s"
            else:
                return f"{segundos}s"
        
        def get_acuracia_glitches(self):
            """Retorna acurácia de glitches"""
            total = self.total_glitches_encontrados + self.total_glitches_perdidos
            if total == 0:
                return 0
            return (self.total_glitches_encontrados / total) * 100
        
        def get_resumo(self):
            """Retorna resumo das estatísticas"""
            return {
                "tempo_total": self.get_tempo_formatado(),
                "fragmentos": self.total_fragmentos_coletados,
                "glitches_encontrados": self.total_glitches_encontrados,
                "acuracia_glitches": f"{self.get_acuracia_glitches():.1f}%",
                "escolhas": self.total_escolhas,
                "cenas_vistas": self.total_cenas_vistas,
                "max_sincronia": f"{self.max_sincronia_alcancada}%",
                "colapsos": self.total_colapsos,
                "saves": self.total_saves,
                "carregamentos": self.total_carregamentos
            }
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "tempo_total_jogo": self.tempo_total_jogo,
                "tempo_simulacao": self.tempo_simulacao,
                "tempo_hub": self.tempo_hub,
                "total_fragmentos_coletados": self.total_fragmentos_coletados,
                "total_glitches_encontrados": self.total_glitches_encontrados,
                "total_glitches_perdidos": self.total_glitches_perdidos,
                "total_escolhas": self.total_escolhas,
                "total_cenas_vistas": self.total_cenas_vistas,
                "max_sincronia_alcancada": self.max_sincronia_alcancada,
                "total_colapsos": self.total_colapsos,
                "total_saves": self.total_saves,
                "total_carregamentos": self.total_carregamentos,
                "inicio_primeira_sessao": self.inicio_primeira_sessao.isoformat() if self.inicio_primeira_sessao else None,
                "ultima_sessao": self.ultima_sessao.isoformat() if self.ultima_sessao else None
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            e = cls()
            e.tempo_total_jogo = data.get("tempo_total_jogo", 0)
            e.tempo_simulacao = data.get("tempo_simulacao", 0)
            e.tempo_hub = data.get("tempo_hub", 0)
            e.total_fragmentos_coletados = data.get("total_fragmentos_coletados", 0)
            e.total_glitches_encontrados = data.get("total_glitches_encontrados", 0)
            e.total_glitches_perdidos = data.get("total_glitches_perdidos", 0)
            e.total_escolhas = data.get("total_escolhas", 0)
            e.total_cenas_vistas = data.get("total_cenas_vistas", 0)
            e.max_sincronia_alcancada = data.get("max_sincronia_alcancada", 0)
            e.total_colapsos = data.get("total_colapsos", 0)
            e.total_saves = data.get("total_saves", 0)
            e.total_carregamentos = data.get("total_carregamentos", 0)
            if data.get("inicio_primeira_sessao"):
                e.inicio_primeira_sessao = datetime.fromisoformat(data["inicio_primeira_sessao"])
            if data.get("ultima_sessao"):
                e.ultima_sessao = datetime.fromisoformat(data["ultima_sessao"])
            return e
    
    # Instância global
    estatisticas = EstatisticasJogador()
