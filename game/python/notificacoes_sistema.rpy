## Sistema de Notificações
## Exibe notificações temporárias na tela

init python:
    class Notificacao:
        """Representa uma notificação"""
        
        def __init__(self, mensagem, tipo="info", duracao=3.0):
            self.mensagem = mensagem
            self.tipo = tipo  # info, sucesso, aviso, erro, fragmento
            self.duracao = duracao
            self.tempo_restante = duracao
            self.visivel = True
            self.icone = self._get_icone()
            self.cor = self._get_cor()
        
        def _get_icone(self):
            """Retorna ícone baseado no tipo"""
            icones = {
                "info": "ℹ️",
                "sucesso": "✅",
                "aviso": "⚠️",
                "erro": "❌",
                "fragmento": "💎",
                "lore": "📖",
                "adulto": "🔥",
                "chave": "🔑",
                "conquista": "🏆"
            }
            return icones.get(self.tipo, "ℹ️")
        
        def _get_cor(self):
            """Retorna cor baseada no tipo"""
            cores = {
                "info": "#00d4ff",
                "sucesso": "#00ff00",
                "aviso": "#ffff00",
                "erro": "#ff0000",
                "fragmento": "#8b00ff",
                "lore": "#00d4ff",
                "adulto": "#ff3366",
                "chave": "#ffd700",
                "conquista": "#ffd700"
            }
            return cores.get(self.tipo, "#ffffff")
        
        def atualizar(self, dt):
            """Atualiza timer da notificação"""
            if self.visivel:
                self.tempo_restante -= dt
                if self.tempo_restante <= 0:
                    self.visivel = False
                    return False
            return self.visivel
    
    class GerenciadorNotificacoes:
        """Gerencia notificações na tela"""
        
        def __init__(self):
            self.notificacoes = []
            self.max_notificacoes = 3
            self.posicao_inicial = 100  # y inicial
        
        def adicionar(self, mensagem, tipo="info", duracao=3.0):
            """Adiciona uma notificação"""
            notificacao = Notificacao(mensagem, tipo, duracao)
            
            # Remove notificações antigas se exceder limite
            if len(self.notificacoes) >= self.max_notificacoes:
                self.notificacoes.pop(0)
            
            self.notificacoes.append(notificacao)
            
            return notificacao
        
        def adicionar_fragmento(self, codigo, raridade, descricao):
            """Adiciona notificação de fragmento coletado"""
            msg = f"Fragmento coletado: {codigo}"
            if descricao:
                msg += f"\n{descricao}"
            
            return self.adicionar(msg, "fragmento", 4.0)
        
        def adicionar_lore(self, titulo, descricao):
            """Adiciona notificação de lore desbloqueada"""
            msg = f"Lore desbloqueada: {titulo}"
            if descricao:
                msg += f"\n{descricao}"
            
            return self.adicionar(msg, "lore", 4.0)
        
        def adicionar_conquista(self, nome, descricao):
            """Adiciona notificação de conquista"""
            msg = f"Conquista desbloqueada: {nome}"
            if descricao:
                msg += f"\n{descricao}"
            
            return self.adicionar(msg, "conquista", 5.0)
        
        def adicionar_sincronia(self, valor, fase):
            """Adiciona notificação de mudança de Sincronia"""
            msg = f"Sincronia: {valor}%"
            if fase:
                msg += f"\n{fase}"
            
            return self.adicionar(msg, "info", 2.0)
        
        def atualizar(self, dt):
            """Atualiza todas as notificações"""
            for notificacao in self.notificacoes:
                notificacao.atualizar(dt)
            
            # Remove notificações expiradas
            self.notificacoes = [n for n in self.notificacoes if n.visivel]
        
        def limpar(self):
            """Remove todas as notificações"""
            self.notificacoes = []
        
        def get_notificacoes(self):
            """Retorna notificações visíveis"""
            return [n for n in self.notificacoes if n.visivel]
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "notificacoes": [
                    {
                        "mensagem": n.mensagem,
                        "tipo": n.tipo,
                        "duracao": n.duracao
                    }
                    for n in self.notificacoes
                ]
            }
    
    # Instância global
    gerenciador_notificacoes = GerenciadorNotificacoes()
