## Variáveis globais do jogo

## Inventário de fragmentos binários coletados
default inventario = []

## Sincronia atual (0-100)
default sincronia = 0

## Lista de fragmentos coletados
default fragmentos_coletados = []

## Lore desbloqueada
default lore_desbloqueada = []

## Progresso do jogo
default progresso = {
    "fragmento_01_completo": False,
    "fragmento_02_completo": False,
    "kaelith_confianca": 0,
    "elena_confianca": 0,
    "verdade_revelada": False,
    "chave_mestra": False
}

## Configurações do jogador
default config_jogador = {
    "idioma": "portuguese",
    "volume_musica": 0.7,
    "volume_sfx": 0.7,
    "volume_voz": 0.7,
    "velocidade_texto": 50,
    "tela_cheia": False
}

## Fragmentos descobertos por tipo
default fragmentos_descobertos = {
    "comum": [],
    "raro": [],
    "lendario": []
}

## Dados da simulação atual
default simulacao_atual = {
    "alvo": None,
    "tipo": None,
    "sincronia_max": 0,
    "fragmentos_encontrados": 0,
    "fragmentos_totais": 0
}

## Histórico de escolhas
default historico_escolhas = []

## Flags de eventos
default flags = {
    "intro_completa": False,
    "tutorial_completo": False,
    "primeiro_fragmento": False,
    "kaelith_mencionada": False,
    "elena_encontrada": False
}
