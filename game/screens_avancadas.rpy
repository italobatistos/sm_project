## Telas de UI Avançadas
## Interfaces do jogo

init python:
    import pygame

transform rain_effect:
    xalign 0.5
    yalign 0.0
    alpha 0.3

transform code_scroll:
    xalign 0.5
    yalign 0.0
    alpha 0.15

## ============================================================
## TELA DE TÍTULO
## ============================================================

screen main_menu():
    tag menu
    
    ## Fundo escuro
    add "#050510"
    
    ## Linhas decorativas de fundo (grade cyberpunk)
    add "#0a0a1a":
        xsize 1920
        ysize 2
        ypos 200
    
    add "#0a0a1a":
        xsize 1920
        ysize 2
        ypos 880
    
    ## Linha vertical central sutil
    add "#0d1525":
        xsize 2
        ysize 1080
        xpos 959
    
    ## Efeito de chuva
    add "gui/rain_overlay.png" at rain_effect
    
    ## Glow traseiro do título
    add "#003344":
        xsize 800
        ysize 200
        xalign 0.5
        yalign 0.15
        alpha 0.15
    
    ## Título principal
    text "{size=80}{color=#00d4ff}SIMULACRUM{/color}{/size}":
        xalign 0.5
        yalign 0.1
        outlines [(3, "#001822", 0, 0)]
    
    text "{size=42}{color=#0088aa}PROTOCOL{/color}{/size}":
        xalign 0.5
        yalign 0.22
        outlines [(2, "#001122", 0, 0)]
    
    ## Linha decorativa abaixo do título
    add "#00d4ff":
        xsize 200
        ysize 2
        xalign 0.5
        ypos 260
        alpha 0.6
    
    ## Versão
    text "{size=14}{color=#334455}v[config.version]{/color}{/size}":
        xalign 0.5
        yalign 0.30
    
    ## Subtítulo
    text "{size=20}{color=#6622aa}Techno-Thriller / Cyberpunk Noir{/color}{/size}":
        xalign 0.5
        yalign 0.35
    
    ## Botões do menu com container
    frame:
        xalign 0.5
        yalign 0.6
        xpadding 60
        ypadding 40
        background None
        
        vbox spacing 18:
            xalign 0.5
            
            textbutton _("INICIAR JOGO"):
                action Start()
                xalign 0.5
                style "menu_button"
            
            textbutton _("CONTINUAR"):
                action ShowMenu("load")
                xalign 0.5
                style "menu_button"
            
            textbutton _("OPÇÕES"):
                action ShowMenu("preferences")
                xalign 0.5
                style "menu_button"
            
            textbutton _("EXTRAS"):
                action ShowMenu("extras_menu")
                xalign 0.5
                style "menu_button"
            
            textbutton _("SAIR"):
                action Quit(confirm=not main_menu)
                xalign 0.5
                style "menu_button"
    
    ## Linha inferior decorativa
    add "#00d4ff":
        xsize 100
        ysize 1
        xalign 0.5
        yalign 0.92
        alpha 0.3
    
    ## Rodapé
    text "{size=12}{color=#222233}SIMULACRUM PROTOCOL © 2026{/color}{/size}":
        xalign 0.5
        yalign 0.96
    
    ## Rodapé
    text "{size=14}{color=#444455}© 2026 Simulacrum Protocol{/color}{/size}":
        xalign 0.5
        yalign 0.95

## ============================================================
## TELA DO HUB / TERMINAL
## ============================================================

screen hub_terminal():
    tag menu
    
    ## Fundo
    add "bg terminal"
    
    ## Overlay de código
    add "gui/code_overlay.png" at code_scroll
    
    ## Título do Hub
    text "{size=36}{color=#00d4ff}TERMINAL DO PROXY{/color}{/size}":
        xalign 0.5
        yalign 0.1
    
    ## Status da Sincronia
    frame:
        xalign 0.5
        yalign 0.2
        background "#1a1a2e"
        padding (20, 10)
        
        hbox spacing 20:
            text "{color=#00d4ff}SINCRONIA:{/color}"
            bar value sistema_sincronia.valor range 100:
                xsize 200
                ysize 20
            text "{color=[sistema_sincronia.get_cor_fase()]}[sistema_sincronia.valor]%{/color}"
    
    ## Menu principal do Hub
    vbox xalign 0.5 yalign 0.4 spacing 30:
        
        textbutton _("Acessar Fragmento de Memória 01"):
            action Jump("fragmento_01")
            xalign 0.5
            style "hub_button"
        
        textbutton _("Verificar Fragmentos Coletados"):
            action ShowMenu("inventario_fragmentos")
            xalign 0.5
            style "hub_button"
        
        textbutton _("Ver Arquivo de Lore"):
            action ShowMenu("arquivo_lore")
            xalign 0.5
            style "hub_button"
        
        textbutton _("Conversar com Kaelith"):
            action Jump("conversa_kaelith")
            xalign 0.5
            style "hub_button"
        
        textbutton _("Opções"):
            action ShowMenu("preferences")
            xalign 0.5
            style "hub_button"
    
    ## Informações laterais
    frame:
        xalign 0.1
        yalign 0.5
        background "#0a0a1a"
        padding (15, 15)
        
        vbox spacing 10:
            text "{size=16}{color=#00d4ff}FRAGMENTOS:{/color}{/size}"
            text "{size=14}{color=#ccccdd}[inventario_global.get_total()]/15{/color}{/size}"
            null height 10
            text "{size=16}{color=#00d4ff}LORE:{/color}{/size}"
            text "{size=14}{color=#ccccdd}[len(inventario_global.lore_desbloqueada)]/8{/color}{/size}"
            null height 10
            text "{size=16}{color=#00d4ff}CONTEÚDO:{/color}{/size}"
            text "{size=14}{color=#ccccdd}[len(inventario_global.conteudo_desbloqueado)]/7{/color}{/size}"

## ============================================================
## INVENTÁRIO DE FRAGMENTOS
## ============================================================

screen inventario_fragmentos():
    tag menu
    
    ## Fundo
    add "#0a0a0f"
    
    ## Título
    text "{size=48}{color=#00d4ff}FRAGMENTOS BINÁRIOS{/color}{/size}":
        xalign 0.5
        yalign 0.05
    
    ## Contador
    text "{size=20}{color=#8888aa}Coletados: [inventario_global.get_total()]/15{/color}{/size}":
        xalign 0.5
        yalign 0.12
    
    ## Grid de fragmentos
    viewport:
        xalign 0.5
        yalign 0.5
        xsize 1600
        ysize 700
        scrollbars "vertical"
        
        grid 5 3 spacing 20:
            for i in range(15):
                $ frag = None
                if i < len(inventario_global.fragmentos):
                    $ frag = inventario_global.fragmentos[i]
                
                $ _bg_frag = "#1a1a2e" if frag else "#0a0a1a"
                
                frame:
                    xsize 300
                    ysize 200
                    background _bg_frag
                    
                    if frag:
                        vbox spacing 5:
                            text "{size=18}{color=#00d4ff}[frag.codigo]{/color}{/size}":
                                xalign 0.5
                            text "{size=14}{color=[frag.raridade]}[frag.raridade.upper()]{/color}{/size}":
                                xalign 0.5
                            text "{size=12}{color=#ccccdd}[frag.descricao]{/color}{/size}":
                                xalign 0.5
                                text_align 0.5
                    else:
                        text "{size=24}{color=#333344}LOCKED{/color}{/size}":
                            xalign 0.5
                            yalign 0.5
    
    ## Botão voltar
    textbutton _("Voltar") action Return() xalign 0.5 yalign 0.95

## ============================================================
## ARQUIVO DE LORE
## ============================================================

screen arquivo_lore():
    tag menu
    
    ## Fundo
    add "#0a0a0f"
    
    ## Título
    text "{size=48}{color=#00d4ff}ARQUIVO SECRETO{/color}{/size}":
        xalign 0.5
        yalign 0.05
    
    ## Lista de lore
    viewport:
        xalign 0.5
        yalign 0.5
        xsize 1200
        ysize 600
        scrollbars "vertical"
        
        vbox spacing 15:
            if not inventario_global.lore_desbloqueada:
                text "{size=20}{color=#8888aa}Nenhuma lore desbloqueada ainda.{/color}{/size}":
                    xalign 0.5
            else:
                for lore in inventario_global.lore_desbloqueada:
                    frame:
                        xfill True
                        background "#1a1a2e"
                        padding (20, 15)
                        
                        text "{size=16}{color=#ccccdd}[lore]{/color}{/size}"
    
    ## Botão voltar
    textbutton _("Voltar") action Return() xalign 0.5 yalign 0.95

## ============================================================
## TELA DE SAVE
## ============================================================

screen save():
    tag menu
    
    ## Fundo
    add "#0a0a0f"
    
    ## Título
    text "{size=48}{color=#00d4ff}SALVAR JOGO{/color}{/size}":
        xalign 0.5
        yalign 0.05
    
    ## Grid de slots
    grid 3 3 xalign 0.5 yalign 0.5 spacing 20:
        for i in range(1, 10):
            $ slot = gerenciador_save.get_slot(i)
            $ tem_save = slot and slot.timestamp is not None
            $ _bg_slot = "#1a1a2e" if tem_save else "#0a0a1a"
            
            button:
                xsize 350
                ysize 200
                background _bg_slot
                
                if tem_save:
                    vbox spacing 10:
                        text "{size=24}{color=#00d4ff}[slot.nome]{/color}{/size}":
                            xalign 0.5
                        text "{size=14}{color=#8888aa}[slot.timestamp]{/color}{/size}":
                            xalign 0.5
                        text "{size=14}{color=#ccccdd}Sincronia: [slot.sincronia]%{/color}{/size}":
                            xalign 0.5
                        text "{size=14}{color=#ccccdd}Fragmentos: [slot.fragmentos]{/color}{/size}":
                            xalign 0.5
                else:
                    text "{size=24}{color=#333344}Slot [i] - Vazio{/color}{/size}":
                        xalign 0.5
                        yalign 0.5
                
                action FileSave(i)
    
    ## Botão voltar
    textbutton _("Voltar") action Return() xalign 0.5 yalign 0.95

## ============================================================
## TELA DE LOAD
## ============================================================

screen load():
    tag menu
    
    ## Fundo
    add "#0a0a0f"
    
    ## Título
    text "{size=48}{color=#00d4ff}CARREGAR JOGO{/color}{/size}":
        xalign 0.5
        yalign 0.05
    
    ## Grid de slots
    grid 3 3 xalign 0.5 yalign 0.5 spacing 20:
        for i in range(1, 10):
            $ slot = gerenciador_save.get_slot(i)
            $ tem_save = slot and slot.timestamp is not None
            $ _bg_slot = "#1a1a2e" if tem_save else "#0a0a1a"
            
            button:
                xsize 350
                ysize 200
                background _bg_slot
                
                if tem_save:
                    vbox spacing 10:
                        text "{size=24}{color=#00d4ff}[slot.nome]{/color}{/size}":
                            xalign 0.5
                        text "{size=14}{color=#8888aa}[slot.timestamp]{/color}{/size}":
                            xalign 0.5
                        text "{size=14}{color=#ccccdd}Sincronia: [slot.sincronia]%{/color}{/size}":
                            xalign 0.5
                        text "{size=14}{color=#ccccdd}Fragmentos: [slot.fragmentos]{/color}{/size}":
                            xalign 0.5
                else:
                    text "{size=24}{color=#333344}Slot [i] - Vazio{/color}{/size}":
                        xalign 0.5
                        yalign 0.5
                
                action FileLoad(i)
    
    ## Botão voltar
    textbutton _("Voltar") action Return() xalign 0.5 yalign 0.95

## ============================================================
## TELA DE OPÇÕES
## ============================================================

screen preferences():
    tag menu
    
    ## Fundo
    add "#0a0a0f"
    
    ## Título
    text "{size=48}{color=#00d4ff}OPÇÕES{/color}{/size}":
        xalign 0.5
        yalign 0.05
    
    ## Configurações
    viewport:
        xalign 0.5
        yalign 0.5
        xsize 800
        ysize 600
        scrollbars "vertical"
        
        vbox spacing 30:
            
            ## Seção de Áudio
            text "{size=28}{color=#00d4ff}ÁUDIO{/color}{/size}"
            
            hbox spacing 20:
                text "{size=20}{color=#ccccdd}Música:{/color}{/size}" xsize 200
                bar value Preference("music volume") range 1.0 xsize 400
            
            hbox spacing 20:
                text "{size=20}{color=#ccccdd}Efeitos:{/color}{/size}" xsize 200
                bar value Preference("sound volume") range 1.0 xsize 400
            
            hbox spacing 20:
                text "{size=20}{color=#ccccdd}Voz:{/color}{/size}" xsize 200
                bar value Preference("voice volume") range 1.0 xsize 400
            
            null height 20
            
            ## Seção de Vídeo
            text "{size=28}{color=#00d4ff}VÍDEO{/color}{/size}"
            
            hbox spacing 20:
                textbutton _("Tela Cheia") action Preference("display", "toggle")
            
            null height 20
            
            ## Seção de Texto
            text "{size=28}{color=#00d4ff}TEXTO{/color}{/size}"
            
            hbox spacing 20:
                text "{size=20}{color=#ccccdd}Velocidade:{/color}{/size}" xsize 200
                bar value Preference("text speed") range 100 xsize 400
            
            hbox spacing 20:
                text "{size=20}{color=#ccccdd}Auto:{/color}{/size}" xsize 200
                bar value Preference("auto-forward time") range 60 xsize 400
            
            null height 20
            
            ## Seção de Idioma
            text "{size=28}{color=#00d4ff}IDIOMA{/color}{/size}"
            
            hbox spacing 20:
                textbutton "Português (BR)" action Language("portuguese")
                textbutton "English" action Language("english")
                textbutton "Español" action Language("spanish")
    
    ## Botão voltar
    textbutton _("Voltar") action Return() xalign 0.5 yalign 0.95

## ============================================================
## TELA DE NOTIFICAÇÃO
## ============================================================

screen notificacao(mensagem, tipo="info"):
    ## Notificação temporária
    zorder 100
    
    frame:
        xalign 0.5
        yalign 0.1
        xsize 600
        background "#1a1a2e"
        padding (20, 15)
        
        hbox spacing 15:
            ## Ícone baseado no tipo
            if tipo == "fragmento":
                text "{size=24}{color=#8b00ff}◆{/color}{/size}"
            elif tipo == "lore":
                text "{size=24}{color=#00d4ff}📖{/color}{/size}"
            elif tipo == "conquista":
                text "{size=24}{color=#ffd700}🏆{/color}{/size}"
            else:
                text "{size=24}{color=#00d4ff}ℹ️{/color}{/size}"
            
            text "{size=18}{color=#ccccdd}[mensagem]{/color}{/size}":
                xalign 0.5
    
    timer 3.0 action Hide("notificacao")

## ============================================================
## TELA DE BARRA DE SINCRONIA (IN-GAME)
## ============================================================

screen barra_sincronia():
    zorder 50
    
    ## Barra de progresso
    frame:
        xalign 0.5
        yalign 0.02
        xsize 500
        background "#0a0a0f"
        padding (10, 5)
        
        vbox spacing 5:
            hbox spacing 10:
                text "{size=14}{color=#00d4ff}SINCRONIA:{/color}{/size}"
                text "{size=14}{color=[sistema_sincronia.get_cor_fase()]}[sistema_sincronia.valor]%{/color}{/size}"
                text "{size=12}{color=[sistema_sincronia.get_cor_fase()]}[sistema_sincronia.get_texto_fase()]{/color}{/size}"
            
            bar value sistema_sincronia.valor range 100:
                xsize 480
                ysize 15

## ============================================================
## TELA DE GLITCHES
## ============================================================

screen glitch_overlay():
    zorder 60
    
    ## Glitches clicáveis
    for glitch in gerenciador_glitches.get_glitches_ativos():
        imagebutton:
            pos (glitch.x, glitch.y)
            idle "gui/glitch_[glitch.tipo].png"
            hover "gui/glitch_[glitch.tipo]_hover.png"
            action [Function(gerenciador_glitches.verificar_clique, glitch.x, glitch.y), Hide("glitch_overlay")]
            sensitive True

## ============================================================
## TELA DE ESTATÍSTICAS
## ============================================================

screen estatisticas():
    tag menu
    
    ## Fundo
    add "#0a0a0f"
    
    ## Título
    text "{size=48}{color=#00d4ff}ESTATÍSTICAS{/color}{/size}":
        xalign 0.5
        yalign 0.05
    
    ## Estatísticas
    vbox xalign 0.5 yalign 0.5 spacing 15:
        $ resumo = estatisticas.get_resumo()
        
        text "{size=20}{color=#ccccdd}Tempo Total: [resumo['tempo_total']]{/color}{/size}"
        text "{size=20}{color=#ccccdd}Fragmentos: [resumo['fragmentos']]{/color}{/size}"
        text "{size=20}{color=#ccccdd}Glitches Encontrados: [resumo['glitches_encontrados']]{/color}{/size}"
        text "{size=20}{color=#ccccdd}Acurácia: [resumo['acuracia_glitches']]{/color}{/size}"
        text "{size=20}{color=#ccccdd}Escolhas: [resumo['escolhas']]{/color}{/size}"
        text "{size=20}{color=#ccccdd}Cenas Vistas: [resumo['cenas_vistas']]{/color}{/size}"
        text "{size=20}{color=#ccccdd}Máx Sincronia: [resumo['max_sincronia']]{/color}{/size}"
        text "{size=20}{color=#ccccdd}Colapsos: [resumo['colapsos']]{/color}{/size}"
    
    ## Botão voltar
    textbutton _("Voltar") action Return() xalign 0.5 yalign 0.95

## ============================================================
## TELA DE CONQUISTAS
## ============================================================

screen conquistas():
    tag menu
    
    ## Fundo
    add "#0a0a0f"
    
    ## Título
    text "{size=48}{color=#00d4ff}CONQUISTAS{/color}{/size}":
        xalign 0.5
        yalign 0.05
    
    ## Grid de conquistas
    viewport:
        xalign 0.5
        yalign 0.5
        xsize 1200
        ysize 600
        scrollbars "vertical"
        
        grid 2 5 spacing 20:
            for conquista_id, conquista_info in CONQUISTAS.items():
                $ desbloqueada = conquista_id in [c["conquista"] for c in progressao_jogo.conquistas]
                $ _bg_conv = "#1a1a2e" if desbloqueada else "#0a0a1a"
                
                frame:
                    xsize 580
                    ysize 100
                    background _bg_conv
                    
                    hbox spacing 15:
                        ## Ícone
                        if desbloqueada:
                            text "{size=32}{color=#ffd700}🏆{/color}{/size}":
                                yalign 0.5
                        else:
                            text "{size=32}{color=#333344}🔒{/color}{/size}":
                                yalign 0.5
                        
                        ## Informações
                        vbox spacing 5:
                            text "{size=16}{color=#00d4ff if desbloqueada else #666688}[conquista_info['nome']]{/color}{/size}"
                            text "{size=12}{color=#8888aa}[conquista_info['descricao']]{/color}{/size}"
    
    ## Botão voltar
    textbutton _("Voltar") action Return() xalign 0.5 yalign 0.95

## ============================================================
## ESTILOS DOS BOTÕES
## ============================================================

style menu_button:
    properties gui.button_properties("menu_button")
    background "#1a1a2e"
    hover_background "#00d4ff"
    padding (40, 15)
    xminimum 300

style menu_button_text:
    size 24
    color "#ccccdd"
    hover_color "#0a0a0f"
    xalign 0.5

style hub_button:
    properties gui.button_properties("hub_button")
    background "#1a1a2e"
    hover_background "#001a2e"
    padding (30, 12)
    xminimum 400

style hub_button_text:
    size 20
    color "#ccccdd"
    hover_color "#00d4ff"
    xalign 0.5
