## Sistema de Save/Load Avançado
## Gerencia saves do jogo com metadata

init python:
    import json
    import os
    from datetime import datetime
    
    class SaveSlot:
        """Representa um slot de save"""
        
        def __init__(self, slot_id):
            self.slot_id = slot_id
            self.nome = f"Slot {slot_id}"
            self.timestamp = None
            self.dados = {}
            self.preview = ""
            self.sincronia = 0
            self.fragmentos = 0
            self.tempo_jogo = 0
        
        def salvar(self, dados, nome=None):
            """Salva dados no slot"""
            self.dados = dados
            self.timestamp = datetime.now().isoformat()
            if nome:
                self.nome = nome
            
            # Extrai dados para preview
            self.sincronia = dados.get("sincronia", 0)
            self.fragmentos = len(dados.get("inventario", []))
            self.preview = dados.get("preview", "")
        
        def carregar(self):
            """Retorna dados do slot"""
            return self.dados
        
        def get_info(self):
            """Retorna informações do slot"""
            return {
                "id": self.slot_id,
                "nome": self.nome,
                "timestamp": self.timestamp,
                "sincronia": self.sincronia,
                "fragmentos": self.fragmentos,
                "preview": self.preview
            }
        
        def to_dict(self):
            """Converte para dicionário"""
            return {
                "slot_id": self.slot_id,
                "nome": self.nome,
                "timestamp": self.timestamp,
                "dados": self.dados,
                "sincronia": self.sincronia,
                "fragmentos": self.fragmentos,
                "preview": self.preview
            }
        
        @classmethod
        def from_dict(cls, data):
            """Cria a partir de dicionário"""
            slot = cls(data["slot_id"])
            slot.nome = data.get("nome", f"Slot {data['slot_id']}")
            slot.timestamp = data.get("timestamp")
            slot.dados = data.get("dados", {})
            slot.sincronia = data.get("sincronia", 0)
            slot.fragmentos = data.get("fragmentos", 0)
            slot.preview = data.get("preview", "")
            return slot
    
    class GerenciadorSave:
        """Gerencia sistema de save/load"""
        
        def __init__(self, diretorio="saves"):
            self.diretorio = diretorio
            self.arquivo_slots = os.path.join(diretorio, "slots.json")
            self.slots = {}
            self.max_slots = 9
            self._carregar_slots()
        
        def _carregar_slots(self):
            """Carrega slots do disco"""
            if os.path.exists(self.arquivo_slots):
                try:
                    with open(self.arquivo_slots, "r", encoding="utf-8") as f:
                        data = json.load(f)
                        for slot_id, slot_data in data.items():
                            self.slots[int(slot_id)] = SaveSlot.from_dict(slot_data)
                except Exception:
                    self.slots = {}
            
            # Inicializa slots vazios
            for i in range(1, self.max_slots + 1):
                if i not in self.slots:
                    self.slots[i] = SaveSlot(i)
        
        def _salvar_slots(self):
            """Salva slots no disco"""
            os.makedirs(self.diretorio, exist_ok=True)
            
            data = {}
            for slot_id, slot in self.slots.items():
                data[str(slot_id)] = slot.to_dict()
            
            with open(self.arquivo_slots, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        
        def salvar(self, slot_id, dados, nome=None):
            """Salva o jogo em um slot"""
            if slot_id < 1 or slot_id > self.max_slots:
                return False
            
            self.slots[slot_id].salvar(dados, nome)
            self._salvar_slots()
            
            return True
        
        def carregar(self, slot_id):
            """Carrega o jogo de um slot"""
            if slot_id in self.slots:
                return self.slots[slot_id].carregar()
            return None
        
        def deletar(self, slot_id):
            """Deleta um slot"""
            if slot_id in self.slots:
                self.slots[slot_id] = SaveSlot(slot_id)
                self._salvar_slots()
                return True
            return False
        
        def listar_slots(self):
            """Lista todos os slots"""
            slots = []
            for i in range(1, self.max_slots + 1):
                if i in self.slots:
                    slots.append(self.slots[i].get_info())
            return slots
        
        def get_slot(self, slot_id):
            """Retorna um slot específico"""
            return self.slots.get(slot_id)
        
        def tem_save(self, slot_id):
            """Verifica se o slot tem save"""
            if slot_id in self.slots:
                return self.slots[slot_id].timestamp is not None
            return False
        
        def get_ultimo_save(self):
            """Retorna o último slot salvo"""
            ultimo = None
            for slot in self.slots.values():
                if slot.timestamp:
                    if ultimo is None or slot.timestamp > ultimo.timestamp:
                        ultimo = slot
            return ultimo
    
    # Instância global
    gerenciador_save = GerenciadorSave()
