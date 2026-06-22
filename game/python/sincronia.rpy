## Sistema de Sincronia

init python:
    class SistemaSincronia:
        """Gerencia a barra de progresso de sincronia"""
        
        def __init__(self):
            self.valor = 0          # 0-100
            self.maximo = 100
            self.modificadores = [] # modificadores temporários
            self.historico = []     # histórico de mudanças
        
        def aumentar(self, quantidade, fonte="desconhecida"):
            """Aumenta a sincronia"""
            valor_anterior = self.valor
            self.valor = min(self.valor + quantidade, self.maximo)
            self.historico.append({
                "antes": valor_anterior,
                "depois": self.valor,
                "quantidade": quantidade,
                "fonte": fonte
            })
            return self.valor
        
        def diminuir(self, quantidade, fonte="desconhecida"):
            """Diminui a sincronia"""
            valor_anterior = self.valor
            self.valor = max(self.valor - quantidade, 0)
            self.historico.append({
                "antes": valor_anterior,
                "depois": self.valor,
                "quantidade": -quantidade,
                "fonte": fonte
            })
            return self.valor
        
        def definir(self, valor, fonte="desconhecida"):
            """Define a sincronia para um valor específico"""
            valor_anterior = self.valor
            self.valor = max(0, min(valor, self.maximo))
            self.historico.append({
                "antes": valor_anterior,
                "depois": self.valor,
                "quantidade": self.valor - valor_anterior,
                "fonte": fonte
            })
            return self.valor
        
        def get_fase(self):
            """Retorna a fase atual baseada na sincronia"""
            if self.valor < 25:
                return "estavel"
            elif self.valor < 50:
                return "instavel"
            elif self.valor < 75:
                return "critica"
            else:
                return "colapso"
        
        def get_cor_fase(self):
            """Retorna a cor da fase atual"""
            fase = self.get_fase()
            cores = {
                "estavel": "#00ff00",
                "instavel": "#ffff00",
                "critica": "#ff8800",
                "colapso": "#ff0000"
            }
            return cores.get(fase, "#ffffff")
        
        def get_texto_fase(self):
            """Retorna o texto descritivo da fase"""
            fase = self.get_fase()
            textos = {
                "estavel": "Sistema Estável",
                "instavel": "Instabilidade Detectada",
                "critica": "Instabilidade Crítica",
                "colapso": "Colapso Iminente"
            }
            return textos.get(fase, "Desconhecido")
        
        def get_porcentagem_glitches(self):
            """Retorna a porcentagem de glitches baseada na fase"""
            fase = self.get_fase()
            porcentagens = {
                "estavel": 10,
                "instavel": 30,
                "critica": 60,
                "colapso": 100
            }
            return porcentagens.get(fase, 0)
        
        def get_tempo_janela_glitch(self):
            """Retorna o tempo da janela de clique baseada na fase"""
            fase = self.get_fase()
            tempos = {
                "estavel": 8.0,
                "instavel": 5.0,
                "critica": 3.0,
                "colapso": 1.5
            }
            return tempos.get(fase, 5.0)
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "valor": self.valor,
                "maximo": self.maximo,
                "historico": self.historico
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            s = cls()
            s.valor = data["valor"]
            s.maximo = data["maximo"]
            s.historico = data.get("historico", [])
            return s
    
    # Instância global
    sistema_sincronia = SistemaSincronia()
    
    # Definições de fase
    FASES = {
        "estavel": {
            "min": 0,
            "max": 24,
            "cor": "#00ff00",
            "texto": "Sistema Estável",
            "glitch_chance": 10,
            "janela_tempo": 8.0
        },
        "instavel": {
            "min": 25,
            "max": 49,
            "cor": "#ffff00",
            "texto": "Instabilidade Detectada",
            "glitch_chance": 30,
            "janela_tempo": 5.0
        },
        "critica": {
            "min": 50,
            "max": 74,
            "cor": "#ff8800",
            "texto": "Instabilidade Crítica",
            "glitch_chance": 60,
            "janela_tempo": 3.0
        },
        "colapso": {
            "min": 75,
            "max": 100,
            "cor": "#ff0000",
            "texto": "Colapso Iminente",
            "glitch_chance": 100,
            "janela_tempo": 1.5
        }
    }
    
    # Eventos de sincronia
    EVENTOS_SINCRONIA = {
        25: "A instabilidade está aumentando. Os glitches começam a aparecer.",
        50: "A Sincronia atingiu 50%. A simulação está instável.",
        75: "Sincronia crítica! A simulação pode colapsar a qualquer momento.",
        90: "Proxy, cuidado! Estamos no limite!",
        100: "COLAPSO DA SIMULAÇÃO! Protocolo de emergência ativado!"
    }
