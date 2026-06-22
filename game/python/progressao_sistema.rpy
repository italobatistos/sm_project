## Sistema de Progressão do Jogo
## Gerencia progresso, desbloqueios e conquistas

init python:
    class ProgressaoJogo:
        """Gerencia progressão e desbloqueios do jogo"""
        
        def __init__(self):
            self.fase_atual = "intro"
            self.cenas_concluidas = []
            self.escolhas_feitas = []
            self.desbloqueios = []
            self.conquistas = []
            self.tempo_total = 0
            self.inicio_jogo = None
        
        def iniciar_jogo(self):
            """Marca início do jogo"""
            self.inicio_jogo = datetime.now()
        
        def registrar_escolha(self, escolha, contexto=""):
            """Registra uma escolha do jogador"""
            self.escolhas_feitas.append({
                "escolha": escolha,
                "contexto": contexto,
                "timestamp": datetime.now().isoformat()
            })
        
        def concluir_cena(self, cena_id):
            """Marca cena como concluída"""
            if cena_id not in self.cenas_concluidas:
                self.cenas_concluidas.append(cena_id)
                return True
            return False
        
        def desbloquear(self, item, tipo="conteudo"):
            """Desbloqueia um item"""
            if item not in self.desbloqueios:
                self.desbloqueios.append({
                    "item": item,
                    "tipo": tipo,
                    "timestamp": datetime.now().isoformat()
                })
                return True
            return False
        
        def adicionar_conquista(self, conquista):
            """Adiciona uma conquista"""
            if conquista not in self.conquistas:
                self.conquistas.append({
                    "conquista": conquista,
                    "timestamp": datetime.now().isoformat()
                })
                return True
            return False
        
        def get_fase(self):
            """Retorna a fase atual do jogo"""
            return self.fase_atual
        
        def set_fase(self, fase):
            """Define a fase atual"""
            self.fase_atual = fase
        
        def get_escolhas_por_contexto(self, contexto):
            """Retorna escolhas de um contexto específico"""
            return [e for e in self.escolhas_feitas if e["contexto"] == contexto]
        
        def get_ultima_escolha(self, contexto=None):
            """Retorna a última escolha"""
            if contexto:
                escolhas = self.get_escolhas_por_contexto(contexto)
                return escolhas[-1] if escolhas else None
            return self.escolhas_feitas[-1] if self.escolhas_feitas else None
        
        def get_total_cenas(self):
            """Retorna total de cenas concluídas"""
            return len(self.cenas_concluidas)
        
        def get_total_escolhas(self):
            """Retorna total de escolhas feitas"""
            return len(self.escolhas_feitas)
        
        def get_total_desbloqueios(self):
            """Retorna total de desbloqueios"""
            return len(self.desbloqueios)
        
        def get_porcentagem_conclusao(self):
            """Retorna porcentagem de conclusão"""
            # Define total de cenas esperado
            total_cenas = 15  # Fragmento 01
            
            cenas_concluidas = self.get_total_cenas()
            
            return min((cenas_concluidas / total_cenas) * 100, 100)
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "fase_atual": self.fase_atual,
                "cenas_concluidas": self.cenas_concluidas,
                "escolhas_feitas": self.escolhas_feitas,
                "desbloqueios": self.desbloqueios,
                "conquistas": self.conquistas,
                "tempo_total": self.tempo_total,
                "inicio_jogo": self.inicio_jogo.isoformat() if self.inicio_jogo else None
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            p = cls()
            p.fase_atual = data.get("fase_atual", "intro")
            p.cenas_concluidas = data.get("cenas_concluidas", [])
            p.escolhas_feitas = data.get("escolhas_feitas", [])
            p.desbloqueios = data.get("desbloqueios", [])
            p.conquistas = data.get("conquistas", [])
            p.tempo_total = data.get("tempo_total", 0)
            if data.get("inicio_jogo"):
                p.inicio_jogo = datetime.fromisoformat(data["inicio_jogo"])
            return p
    
    # Conquistas disponíveis
    CONQUISTAS = {
        "primeiro_fragmento": {
            "nome": "Primeiro Fragmento",
            "descricao": "Coletou seu primeiro fragmento binário",
            "icone": "trophy_bronze"
        },
        "fragmento_raro": {
            "nome": "Caçador de Fragmentos",
            "descricao": "Coletou um fragmento raro",
            "icone": "trophy_prata"
        },
        "fragmento_lendario": {
            "nome": "Lenda dos Códigos",
            "descricao": "Coletou um fragmento lendário",
            "icone": "trophy_ouro"
        },
        "sincronia_50": {
            "nome": "Conexão Profunda",
            "descricao": "Alcançou 50% de Sincronia",
            "icone": "heart_half"
        },
        "sincronia_100": {
            "nome": "Sincronia Total",
            "descricao": "Alcançou 100% de Sincronia",
            "icone": "heart_full"
        },
        "chave_mestra": {
            "nome": "Mestre dos Códigos",
            "descricao": "Reuniu os dois fragmentos da Chave Mestra",
            "icone": "key"
        },
        "todas_lore": {
            "nome": "Historiador",
            "descricao": "Desbloqueou toda a lore do Fragmento 01",
            "icone": "book"
        },
        "todas_adulto": {
            "nome": "Conhecedor",
            "descricao": "Desbloqueou todo o conteúdo adulto do Fragmento 01",
            "icone": "flame"
        },
        "explorador": {
            "nome": "Explorador",
            "descricao": "Investigou todas as opções do quarto",
            "icone": "magnifier"
        },
        "sobrevivente": {
            "nome": "Sobrevivente",
            "descricao": "Completou o Fragmento 01 sem colapsar",
            "icone": "shield"
        }
    }
    
    # Instância global
    progressao_jogo = ProgressaoJogo()
