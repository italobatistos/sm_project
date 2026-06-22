## Sistema de Sincronia
## Gerencia barra de progresso e fases do jogo

init python:
    class SistemaSincronia:
        """Gerencia a barra de Sincronia do jogo"""
        
        # Limites das fases
        FASE_ESTAVEL_MAX = 24
        FASE_INSTAVEL_MAX = 49
        FASE_CRITICA_MAX = 74
        FASE_COLAPSO_MAX = 100
        
        # Cores das fases
        COR_ESTAVEL = "#00ff00"
        COR_INSTAVEL = "#ffff00"
        COR_CRITICA = "#ff8800"
        COR_COLAPSO = "#ff0000"
        
        # Textos das fases
        TEXTO_ESTAVEL = "Sistema Estável"
        TEXTO_INSTAVEL = "Instabilidade Detectada"
        TEXTO_CRITICA = "Instabilidade Crítica"
        TEXTO_COLAPSO = "Colapso Iminente"
        
        # Chance de glitch por fase
        CHANCE_GLITCH_ESTAVEL = 10
        CHANCE_GLITCH_INSTAVEL = 30
        CHANCE_GLITCH_CRITICA = 60
        CHANCE_GLITCH_COLAPSO = 100
        
        # Tempo de janela de clique por fase
        JANELA_ESTAVEL = 8.0
        JANELA_INSTAVEL = 5.0
        JANELA_CRITICA = 3.0
        JANELA_COLAPSO = 1.5
        
        def __init__(self):
            self.valor = 0
            self.maximo = 100
            self.fase_anterior = None
            self.historico = []
            self.eventos_disparados = set()
        
        def aumentar(self, quantidade, fonte="desconhecida"):
            """Aumenta a Sincronia"""
            valor_anterior = self.valor
            self.valor = min(self.valor + quantidade, self.maximo)
            
            self.historico.append({
                "tipo": "aumento",
                "antes": valor_anterior,
                "depois": self.valor,
                "quantidade": quantidade,
                "fonte": fonte,
                "timestamp": datetime.now().isoformat()
            })
            
            # Verifica mudanças de fase
            self._verificar_mudanca_fase()
            
            return self.valor
        
        def diminuir(self, quantidade, fonte="desconhecida"):
            """Diminui a Sincronia"""
            valor_anterior = self.valor
            self.valor = max(self.valor - quantidade, 0)
            
            self.historico.append({
                "tipo": "diminuicao",
                "antes": valor_anterior,
                "depois": self.valor,
                "quantidade": quantidade,
                "fonte": fonte,
                "timestamp": datetime.now().isoformat()
            })
            
            self._verificar_mudanca_fase()
            
            return self.valor
        
        def definir(self, valor, fonte="desconhecida"):
            """Define a Sincronia para um valor específico"""
            valor_anterior = self.valor
            self.valor = max(0, min(valor, self.maximo))
            
            self.historico.append({
                "tipo": "definicao",
                "antes": valor_anterior,
                "depois": self.valor,
                "quantidade": self.valor - valor_anterior,
                "fonte": fonte,
                "timestamp": datetime.now().isoformat()
            })
            
            self._verificar_mudanca_fase()
            
            return self.valor
        
        def get_fase(self):
            """Retorna a fase atual"""
            if self.valor <= self.FASE_ESTAVEL_MAX:
                return "estavel"
            elif self.valor <= self.FASE_INSTAVEL_MAX:
                return "instavel"
            elif self.valor <= self.FASE_CRITICA_MAX:
                return "critica"
            else:
                return "colapso"
        
        def get_cor_fase(self):
            """Retorna a cor da fase atual"""
            fase = self.get_fase()
            cores = {
                "estavel": self.COR_ESTAVEL,
                "instavel": self.COR_INSTAVEL,
                "critica": self.COR_CRITICA,
                "colapso": self.COR_COLAPSO
            }
            return cores.get(fase, "#ffffff")
        
        def get_texto_fase(self):
            """Retorna o texto da fase atual"""
            fase = self.get_fase()
            textos = {
                "estavel": self.TEXTO_ESTAVEL,
                "instavel": self.TEXTO_INSTAVEL,
                "critica": self.TEXTO_CRITICA,
                "colapso": self.TEXTO_COLAPSO
            }
            return textos.get(fase, "Desconhecido")
        
        def get_chance_glitch(self):
            """Retorna a chance de aparecer glitch"""
            fase = self.get_fase()
            chances = {
                "estavel": self.CHANCE_GLITCH_ESTAVEL,
                "instavel": self.CHANCE_GLITCH_INSTAVEL,
                "critica": self.CHANCE_GLITCH_CRITICA,
                "colapso": self.CHANCE_GLITCH_COLAPSO
            }
            return chances.get(fase, 0)
        
        def get_tempo_janela(self):
            """Retorna o tempo da janela de clique"""
            fase = self.get_fase()
            tempos = {
                "estavel": self.JANELA_ESTAVEL,
                "instavel": self.JANELA_INSTAVEL,
                "critica": self.JANELA_CRITICA,
                "colapso": self.JANELA_COLAPSO
            }
            return tempos.get(fase, 5.0)
        
        def deve_mostrar_glitch(self):
            """Verifica se deve mostrar glitch baseado na chance"""
            import random
            chance = self.get_chance_glitch()
            return random.randint(1, 100) <= chance
        
        def _verificar_mudanca_fase(self):
            """Verifica e dispara eventos de mudança de fase"""
            fase_atual = self.get_fase()
            
            if self.fase_anterior != fase_atual:
                self.fase_anterior = fase_atual
        
        def get_evento_fase(self):
            """Retorna evento associado à fase atual"""
            fase = self.get_fase()
            valor = self.valor
            
            # Eventos específicos por valor
            if 25 not in self.eventos_disparados and valor >= 25:
                self.eventos_disparados.add(25)
                return {
                    "tipo": "instabilidade",
                    "mensagem": "A instabilidade está aumentando. Os glitches começam a aparecer."
                }
            
            if 50 not in self.eventos_disparados and valor >= 50:
                self.eventos_disparados.add(50)
                return {
                    "tipo": "critico",
                    "mensagem": "A Sincronia atingiu 50%. A simulação está instável."
                }
            
            if 75 not in self.eventos_disparados and valor >= 75:
                self.eventos_disparados.add(75)
                return {
                    "tipo": "colapso",
                    "mensagem": "Sincronia crítica! A simulação pode colapsar a qualquer momento."
                }
            
            if 90 not in self.eventos_disparados and valor >= 90:
                self.eventos_disparados.add(90)
                return {
                    "tipo": "limite",
                    "mensagem": "Proxy, cuidado! Estamos no limite!"
                }
            
            if 100 not in self.eventos_disparados and valor >= 100:
                self.eventos_disparados.add(100)
                return {
                    "tipo": "colapso_total",
                    "mensagem": "COLAPSO DA SIMULAÇÃO! Protocolo de emergência ativado!"
                }
            
            return None
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "valor": self.valor,
                "maximo": self.maximo,
                "fase_anterior": self.fase_anterior,
                "historico": self.historico[-50:],  # Últimos 50 registros
                "eventos_disparados": list(self.eventos_disparados)
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            s = cls()
            s.valor = data.get("valor", 0)
            s.maximo = data.get("maximo", 100)
            s.fase_anterior = data.get("fase_anterior")
            s.historico = data.get("historico", [])
            s.eventos_disparados = set(data.get("eventos_disparados", []))
            return s
    
    # Instância global
    sistema_sincronia = SistemaSincronia()
