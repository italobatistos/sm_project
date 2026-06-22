## Sistema Principal de Fragmentos Binários
## Gerencia coleta, compilação e desbloqueio de fragmentos

init python:
    import json
    import os
    from datetime import datetime
    
    class FragmentoBinario:
        """Representa um fragmento binário coletável"""
        
        def __init__(self, codigo, raridade, revela, descricao="", posicao=(0,0)):
            self.codigo = codigo
            self.raridade = raridade  # comum, raro, lendario
            self.revela = revela      # lore, adulto, chave_mestra
            self.descricao = descricao
            self.posicao = posicao
            self.coletado = False
            self.momento_coleta = None
        
        def coletar(self):
            """Marca fragmento como coletado"""
            if not self.coletado:
                self.coletado = True
                self.momento_coleta = datetime.now().isoformat()
                return True
            return False
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "codigo": self.codigo,
                "raridade": self.raridade,
                "revela": self.revela,
                "descricao": self.descricao,
                "posicao": list(self.posicao),
                "coletado": self.coletado,
                "momento_coleta": self.momento_coleta
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            f = cls(
                data["codigo"],
                data["raridade"],
                data["revela"],
                data.get("descricao", ""),
                tuple(data.get("posicao", [0, 0]))
            )
            f.coletado = data.get("coletado", False)
            f.momento_coleta = data.get("momento_coleta")
            return f
    
    class CatalogoFragmentos:
        """Catálogo de todos os fragmentos do jogo"""
        
        def __init__(self):
            self.fragmentos = {}
            self._inicializar_fragmentos()
        
        def _inicializar_fragmentos(self):
            """Inicializa todos os fragmentos do Fragmento 01"""
            
            # Fragmentos Comuns (5)
            self.fragmentos["01001011"] = FragmentoBinario(
                "01001011", "comum", "lore",
                "Código de Dante - Documento financeiro",
                (400, 300)
            )
            self.fragmentos["10110100"] = FragmentoBinario(
                "10110100", "comum", "adulto",
                "Ângulo extra - costas",
                (1200, 400)
            )
            self.fragmentos["00101110"] = FragmentoBinario(
                "00101110", "comum", "lore",
                "Foto antiga de Elena",
                (600, 500)
            )
            self.fragmentos["10010110"] = FragmentoBinario(
                "10010110", "comum", "adulto",
                "Pose alternativa",
                (800, 350)
            )
            self.fragmentos["11001010"] = FragmentoBinario(
                "11001010", "comum", "adulto",
                "Pose extra",
                (1000, 450)
            )
            
            # Fragmentos Raros (5)
            self.fragmentos["00110101"] = FragmentoBinario(
                "00110101", "raro", "lore",
                "Email suspeito de Dante",
                (500, 400)
            )
            self.fragmentos["11010011"] = FragmentoBinario(
                "11010011", "raro", "adulto",
                "Fetiche oculto - pés",
                (1300, 350)
            )
            self.fragmentos["01110010"] = FragmentoBinario(
                "01110010", "raro", "lore",
                "Registro médico de Elena",
                (700, 300)
            )
            self.fragmentos["00011101"] = FragmentoBinario(
                "00011101", "raro", "lore",
                "Gravação de áudio secreta",
                (900, 450)
            )
            self.fragmentos["11100010"] = FragmentoBinario(
                "11100010", "raro", "adulto",
                "Cena expandida",
                (1100, 400)
            )
            
            # Fragmentos Lendários (5)
            self.fragmentos["11010011"] = FragmentoBinario(
                "11010011", "lendario", "chave_mestra",
                "Código de Kaelith - Parte 1",
                (600, 250)
            )
            self.fragmentos["01011010"] = FragmentoBinario(
                "01011010", "lendario", "adulto",
                "Cena completa alternativa",
                (1400, 300)
            )
            self.fragmentos["10100101"] = FragmentoBinario(
                "10100101", "lendario", "lore",
                "Verdade sobre Dante",
                (800, 200)
            )
            self.fragmentos["01000111"] = FragmentoBinario(
                "01000111", "lendario", "chave_mestra",
                "Código de Kaelith - Parte 2",
                (1000, 250)
            )
            self.fragmentos["01011010"] = FragmentoBinario(
                "01011010", "lendario", "lore",
                "Verdade sobre Elena",
                (1200, 200)
            )
        
        def get_fragmento(self, codigo):
            """Retorna um fragmento pelo código"""
            return self.fragmentos.get(codigo)
        
        def get_por_raridade(self, raridade):
            """Retorna fragmentos de uma raridade"""
            return [f for f in self.fragmentos.values() if f.raridade == raridade]
        
        def get_coletados(self):
            """Retorna fragmentos coletados"""
            return [f for f in self.fragmentos.values() if f.coletado]
        
        def get_nao_coletados(self):
            """Retorna fragmentos não coletados"""
            return [f for f in self.fragmentos.values() if not f.coletado]
        
        def get_total_coletados(self):
            """Retorna total de fragmentos coletados"""
            return len(self.get_coletados())
        
        def get_total(self):
            """Retorna total de fragmentos"""
            return len(self.fragmentos)
    
    class InventarioFragmentos:
        """Gerencia inventário do jogador"""
        
        def __init__(self):
            self.fragmentos = []
            self.lore_desbloqueada = []
            self.conteudo_desbloqueado = []
        
        def adicionar(self, fragmento):
            """Adiciona fragmento ao inventário"""
            if not self.possui(fragmento.codigo):
                self.fragmentos.append(fragmento)
                
                # Desbloqueia lore
                if fragmento.revela == "lore":
                    self.lore_desbloqueada.append(fragmento.descricao)
                
                # Desbloqueia conteúdo adulto
                elif fragmento.revela == "adulto":
                    self.conteudo_desbloqueado.append(fragmento.descricao)
                
                return True
            return False
        
        def possui(self, codigo):
            """Verifica se possui o fragmento"""
            return any(f.codigo == codigo for f in self.fragmentos)
        
        def get_por_raridade(self, raridade):
            """Retorna fragmentos por raridade"""
            return [f for f in self.fragmentos if f.raridade == raridade]
        
        def get_por_tipo(self, revela):
            """Retorna fragmentos por tipo"""
            return [f for f in self.fragmentos if f.revela == revela]
        
        def get_total(self):
            """Retorna total de fragmentos"""
            return len(self.fragmentos)
        
        def get_porcentagem(self):
            """Retorna porcentagem coletada"""
            catalogo = CatalogoFragmentos()
            total = catalogo.get_total()
            if total == 0:
                return 0
            return (len(self.fragmentos) / total) * 100
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "fragmentos": [f.to_dict() for f in self.fragmentos],
                "lore_desbloqueada": self.lore_desbloqueada,
                "conteudo_desbloqueado": self.conteudo_desbloqueado
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            inv = cls()
            inv.fragmentos = [FragmentoBinario.from_dict(f) for f in data.get("fragmentos", [])]
            inv.lore_desbloqueada = data.get("lore_desbloqueada", [])
            inv.conteudo_desbloqueado = data.get("conteudo_desbloqueado", [])
            return inv
    
    # Instâncias globais
    catalogo_fragmentos = CatalogoFragmentos()
    inventario_global = InventarioFragmentos()
