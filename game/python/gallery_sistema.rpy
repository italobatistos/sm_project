## gallery_sistema.rpy — Sistema de Gallery, Replay e Music Room
## Inspirado no padrão Eternum/Honey Selector

init python:

    ## ============================================================
    ## IMAGE GALLERY
    ## ============================================================
    
    g = Gallery()
    
    ## Transições da galeria
    g.enter_transition = dissolve
    g.intra_transition = dissolve
    g.exit_transition = dissolve
    g.transition = dissolve
    
    ## Aparência dos botões
    g.locked_button = "gui/button/locked_background.png"
    g.hover_border = "gui/button/hover_background.png"
    g.idle_border = "gui/button/idle_background.png"
    
    ## ============================================================
    ## BOTÕES — FRAGMENTO 01: SINCRONIA MORTA
    ## ============================================================
    
    ## Elena — Introdução
    g.button("elena_intro")
    g.condition("persistent.elena_intro_unlocked")
    g.image("bg quarto_dante", "elena costas")
    g.unlock_image("bg quarto_dante", "elena costas")
    
    g.button("elena_contato")
    g.condition("persistent.elena_contato_unlocked")
    g.image("bg quarto_dante", "elena frente")
    g.unlock_image("bg quarto_dante", "elena frente")
    
    g.button("elena_confidente")
    g.condition("persistent.elena_confidente_unlocked")
    g.image("bg quarto_dante", "elena sorrindo")
    g.unlock_image("bg quarto_dante", "elena sorrindo")
    
    ## Glitches
    g.button("glitch_01")
    g.condition("persistent.glitch_01_unlocked")
    g.image("bg glitch_01")
    g.unlock_image("bg glitch_01")
    
    g.button("glitch_02")
    g.condition("persistent.glitch_02_unlocked")
    g.image("bg glitch_02")
    g.unlock_image("bg glitch_02")
    
    g.button("glitch_03")
    g.condition("persistent.glitch_03_unlocked")
    g.image("bg glitch_03")
    g.unlock_image("bg glitch_03")
    
    ## Cenas Especiais
    g.button("cena_contato")
    g.condition("persistent.cena_contato_unlocked")
    g.image("bg quarto_dante")
    g.unlock_image("bg quarto_dante")
    
    g.button("cena_calibracao")
    g.condition("persistent.cena_calibracao_unlocked")
    g.image("bg terminal_real")
    g.unlock_image("bg terminal_real")
    
    g.button("cena_climax")
    g.condition("persistent.cena_climax_unlocked")
    g.image("bg quarto_dante")
    g.unlock_image("bg quarto_dante")
    
    ## Plot Twist
    g.button("plot_twist")
    g.condition("persistent.plot_twist_unlocked")
    g.image("bg terminal_real")
    g.unlock_image("bg terminal_real")
    
    ## ============================================================
    ## MUSIC ROOM
    ## ============================================================
    
    mr = MusicRoom(fadeout=1.0, fadein=0.5)
    
    ## Adiciona músicas (quando existirem)
    ## mr.add("audio/bgm_main_menu.ogg", always_unlocked=True)
    ## mr.add("audio/bgm_terminal.ogg")
    ## mr.add("audio/bgm_simulacao.ogg")
    ## mr.add("audio/bgm_tensao.ogg")
    ## mr.add("audio/bgm_elena.ogg")
    ## mr.add("audio/bgm_climax.ogg")
    ## mr.add("audio/bgm_plot_twist.ogg")

## ============================================================
## PERSISTENT — Desbloqueios da Galeria
## ============================================================

default persistent.elena_intro_unlocked = False
default persistent.elena_contato_unlocked = False
default persistent.elena_confidente_unlocked = False
default persistent.glitch_01_unlocked = False
default persistent.glitch_02_unlocked = False
default persistent.glitch_03_unlocked = False
default persistent.cena_contato_unlocked = False
default persistent.cena_calibracao_unlocked = False
default persistent.cena_climax_unlocked = False
default persistent.plot_twist_unlocked = False

default persistent.gallery_page = 0

## ============================================================
## FUNÇÕES DE DESBLOQUEIO
## ============================================================

init python:

    def desbloquear_gallery(cena):
        """Desbloqueia uma cena na galeria"""
        setattr(persistent, cena + "_unlocked", True)

## ============================================================
## TELA PRINCIPAL DO HUB EXTRA
## ============================================================

screen extras_menu():
    tag menu
    
    add "#0a0a1a"
    
    ## Título
    text "{size=48}{color=#00d4ff}EXTRAS{/color}{/size}":
        xalign 0.5
        yalign 0.08
    
    ## Linha decorativa
    add "#00d4ff":
        xsize 200
        ysize 2
        xalign 0.5
        yalign 0.14
        alpha 0.5
    
    ## Grid de opções
    grid 2 2 xalign 0.5 yalign 0.5 spacing 40:
        
        ## Scene Gallery
        textbutton _("GALERIA DE CENAS"):
            action ShowMenu("scene_gallery")
            style "extras_button"
        
        ## Music Room
        textbutton _("SALÃO DE MÚSICAS"):
            action ShowMenu("music_room_screen")
            style "extras_button"
        
        ## Replay
        textbutton _("REPETIR CENAS"):
            action ShowMenu("replay_menu")
            style "extras_button"
        
        ## Voltar
        textbutton _("VOLTAR"):
            action Return()
            style "extras_button"

## ============================================================
## TELA DA GALERIA DE CENAS
## ============================================================

screen scene_gallery():
    tag menu
    
    add "#0a0a1a"
    
    ## Título
    text "{size=40}{color=#00d4ff}GALERIA DE CENAS{/color}{/size}":
        xalign 0.5
        yalign 0.05
    
    ## Contador
    text "{size=16}{color=#666688}[g.get_fraction(None, '{seen}/{total} desbloqueadas')]{/color}{/size}":
        xalign 0.5
        yalign 0.12
    
    ## Grid de thumbnails
    grid 4 3 xalign 0.5 yalign 0.55 spacing 20:
        
        ## Linha 1 — Elena
        add g.make_button("elena_intro", "gui/button/placeholder_elena.png", xalign=0.5, yalign=0.5)
        add g.make_button("elena_contato", "gui/button/placeholder_elena2.png", xalign=0.5, yalign=0.5)
        add g.make_button("elena_confidente", "gui/button/placeholder_elena3.png", xalign=0.5, yalign=0.5)
        add g.make_button("glitch_01", "gui/button/placeholder_glitch.png", xalign=0.5, yalign=0.5)
        
        ## Linha 2 — Glitches e Cenas
        add g.make_button("glitch_02", "gui/button/placeholder_glitch2.png", xalign=0.5, yalign=0.5)
        add g.make_button("glitch_03", "gui/button/placeholder_glitch3.png", xalign=0.5, yalign=0.5)
        add g.make_button("cena_contato", "gui/button/placeholder_cena.png", xalign=0.5, yalign=0.5)
        add g.make_button("cena_calibracao", "gui/button/placeholder_cena2.png", xalign=0.5, yalign=0.5)
        
        ## Linha 3 — Clímax e Plot Twist
        add g.make_button("cena_climax", "gui/button/placeholder_climax.png", xalign=0.5, yalign=0.5)
        add g.make_button("plot_twist", "gui/button/placeholder_twist.png", xalign=0.5, yalign=0.5)
        
        ## Espaços vazios
        null
        null
    
    ## Navegação
    hbox xalign 0.5 yalign 0.92 spacing 30:
        textbutton "{size=20}{color=#00d4ff}← VOLTAR{/color}{/size}":
            action ShowMenu("extras_menu")
            style "navigation_button"
        
        textbutton "{size=20}{color=#00d4ff}PRÓXIMA →{/color}{/size}":
            action g.Next(unlocked=True)
            style "navigation_button"
        
        textbutton "{size=20}{color=#00d4ff}← ANTERIOR{/color}{/size}":
            action g.Previous(unlocked=True)
            style "navigation_button"

## ============================================================
## TELA DO MUSIC ROOM
## ============================================================

screen music_room_screen():
    tag menu
    
    add "#0a0a1a"
    
    ## Título
    text "{size=40}{color=#00d4ff}SALÃO DE MÚSICAS{/color}{/size}":
        xalign 0.5
        yalign 0.08
    
    ## Lista de músicas
    vbox xalign 0.5 yalign 0.4 spacing 15:
        
        ## Placeholder — descomentar quando tiver áudio
        ## textbutton "Tema Principal" action mr.Play("audio/bgm_main_menu.ogg") style "music_button"
        ## textbutton "Terminal" action mr.Play("audio/bgm_terminal.ogg") style "music_button"
        ## textbutton "Simulação" action mr.Play("audio/bgm_simulacao.ogg") style "music_button"
        ## textbutton "Tensão" action mr.Play("audio/bgm_tensao.ogg") style "music_button"
        ## textbutton "Elena" action mr.Play("audio/bgm_elena.ogg") style "music_button"
        ## textbutton "Clímax" action mr.Play("audio/bgm_climax.ogg") style "music_button"
        ## textbutton "Plot Twist" action mr.Play("audio/bgm_plot_twist.ogg") style "music_button"
        
        text "{size=18}{color=#666688}Nenhuma música disponível ainda.{/color}{/size}":
            xalign 0.5
    
    ## Controles
    hbox xalign 0.5 yalign 0.85 spacing 30:
        textbutton "{size=20}{color=#00d4ff}◀ ANTERIOR{/color}{/size}":
            action mr.Previous()
            style "navigation_button"
        
        textbutton "{size=20}{color=#00d4ff}PLAY / PAUSE{/color}{/size}":
            action mr.TogglePlay()
            style "navigation_button"
        
        textbutton "{size=20}{color=#00d4ff}PRÓXIMA ▶{/color}{/size}":
            action mr.Next()
            style "navigation_button"
        
        textbutton "{size=20}{color=#00d4ff}STOP{/color}{/size}":
            action mr.Stop()
            style "navigation_button"
    
    ## Voltar
    textbutton "{size=20}{color=#00d4ff}← VOLTAR{/color}{/size}":
        action ShowMenu("extras_menu")
        xalign 0.5
        yalign 0.95
        style "navigation_button"
    
    ## Inicia música ao entrar
    on "replace" action mr.Play()

## ============================================================
## TELA DE REPLAY
## ============================================================

screen replay_menu():
    tag menu
    
    add "#0a0a1a"
    
    ## Título
    text "{size=40}{color=#00d4ff}REPETIR CENAS{/color}{/size}":
        xalign 0.5
        yalign 0.08
    
    ## Subtítulo
    text "{size=16}{color=#666688}Selecione uma cena para repetir{/color}{/size}":
        xalign 0.5
        yalign 0.14
    
    ## Lista de cenas replayáveis
    vbox xalign 0.5 yalign 0.5 spacing 12:
        
        ## Fragmento 01 — Calibração 0-25%
        text "{size=20}{color=#00d4ff}FRAGMENTO 01: SINCRONIA MORTA{/color}{/size}":
            xalign 0.5
        
        null height 5
        
        hbox xalign 0.5 spacing 20:
            textbutton "{size=18}Introdução de Elena{/color}{/size}":
                action Replay("replay_elena_intro", scope={"sincronia": 0})
                style "replay_button"
            
            textbutton "{size=18}Contato Físico{/color}{/size}":
                action Replay("replay_contato_fisico", scope={"sincronia": 10})
                style "replay_button"
            
            textbutton "{size=18}Investigar Quarto{/color}{/size}":
                action Replay("replay_investigar_quarto", scope={"sincronia": 15})
                style "replay_button"
        
        null height 10
        
        ## Calibração 25-50%
        text "{size=20}{color=#00d4ff}CALIBRAÇÃO 25-50%{/color}{/size}":
            xalign 0.5
        
        null height 5
        
        hbox xalign 0.5 spacing 20:
            textbutton "{size=18}Calibração Física{/color}{/size}":
                action Replay("replay_calibracao_fisica", scope={"sincronia": 25})
                style "replay_button"
            
            textbutton "{size=18}Memórias Superficiais{/color}{/size}":
                action Replay("replay_memorias", scope={"sincronia": 25})
                style "replay_button"
            
            textbutton "{size=18}Testar Limites{/color}{/size}":
                action Replay("replay_limites", scope={"sincronia": 25})
                style "replay_button"
        
        null height 10
        
        ## Calibração 50-75%
        text "{size=20}{color=#00d4ff}CALIBRAÇÃO 50-75%{/color}{/size}":
            xalign 0.5
        
        null height 5
        
        hbox xalign 0.5 spacing 20:
            textbutton "{size=18}Continuar Calibração{/color}{/size}":
                action Replay("replay_continuar", scope={"sincronia": 50})
                style "replay_button"
            
            textbutton "{size=18}Forçar até 75%{/color}{/size}":
                action Replay("replay_forcar_75", scope={"sincronia": 50})
                style "replay_button"
        
        null height 10
        
        ## Clímax e Plot Twist
        text "{size=20}{color=#00d4ff}CLÍMAX & PLOT TWIST{/color}{/size}":
            xalign 0.5
        
        null height 5
        
        hbox xalign 0.5 spacing 20:
            textbutton "{size=18}Confessar para Elena{/color}{/size}":
                action Replay("replay_confessar", scope={"sincronia": 75})
                style "replay_button"
            
            textbutton "{size=18}Clímax 100%{/color}{/size}":
                action Replay("replay_climax", scope={"sincronia": 90})
                style "replay_button"
            
            textbutton "{size=18}Plot Twist Final{/color}{/size}":
                action Replay("replay_plot_twist", scope={"sincronia": 100})
                style "replay_button"
    
    ## Voltar
    textbutton "{size=20}{color=#00d4ff}← VOLTAR{/color}{/size}":
        action ShowMenu("extras_menu")
        xalign 0.5
        yalign 0.95
        style "navigation_button"

## ============================================================
## ESTILOS
## ============================================================

style extras_button:
    xsize 350
    ysize 80
    background "#0d1525"
    hover_background "#1a2a3a"
    insensitive_background "#222233"

style extras_button_text:
    size 24
    color "#556688"
    hover_color "#00ffff"
    xalign 0.5
    yalign 0.5

style music_button:
    xsize 400
    ysize 50
    background "#0d1525"
    hover_background "#1a2a3a"

style music_button_text:
    size 20
    color "#8888aa"
    hover_color "#00ffff"
    xalign 0.5
    yalign 0.5

style replay_button:
    xsize 220
    ysize 50
    background "#0d1525"
    hover_background "#1a2a3a"

style replay_button_text:
    size 16
    color "#8888aa"
    hover_color "#00ffff"
    xalign 0.5
    yalign 0.5

style navigation_button_text:
    size 20
    color "#00d4ff"
    hover_color "#00ffff"
