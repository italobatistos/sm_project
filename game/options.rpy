## options.rpy — Configurações do Simulacrum Protocol

define config.name = _("Simulacrum Protocol")
define config.version = "0.1.0"

define gui.about = _("""
Simulacrum Protocol — Techno-Thriller Erótico / Cyberpunk Noir

Um jogo de investigação psicológica onde você hackeia memórias
e descobre verdades que nenhuma máquina deveria revelar.
""")

define build.name = "SimulacrumProtocol"

## Resolução padrão
define config.screen_width = 1920
define config.screen_height = 1080

## Título da janela
define config.window_title = _("Simulacrum Protocol")

## Cor de fundo padrão
define gui.background_color = "#0a0a0f"

## Fontes
define gui.text_font = "gui/font.ttf"
define gui.name_text_font = "gui/font.ttf"
define gui.interface_text_font = "gui/font.ttf"

## Cores do tema cyberpunk
define gui.accent_color = "#00d4ff"
define gui.idle_color = "#8888aa"
define gui.idle_small_color = "#666688"
define gui.hover_color = "#00ffff"
define gui.selected_color = "#00d4ff"
define gui.insensitive_color = "#444455"
define gui.muted_color = "#333344"
define gui.hover_muted_color = "#444466"

## Cores do diálogo
define gui.text_color = "#ccccdd"
define gui.name_color = "#00d4ff"
define gui.interface_text_color = "#ccccdd"

## Tamanhos
define gui.text_size = 24
define gui.name_text_size = 28
define gui.interface_text_size = 22
define gui.label_text_size = 28
define gui.notify_text_size = 18
define gui.title_text_size = 48

## Textbox
define gui.textbox_height = 278
define gui.textbox_yalign = 1.0

## Namebox
define gui.name_xpos = 360
define gui.name_ypos = 0
define gui.name_xalign = 0.0
define gui.namebox_width = None
define gui.namebox_height = None
define gui.namebox_borders = Borders(5, 5, 5, 5)
define gui.namebox_tile = False

## Diálogo
define gui.dialogue_xpos = 402
define gui.dialogue_ypos = 75
define gui.dialogue_width = 1116
define gui.dialogue_text_xalign = 0.0

## Aliases do dialogue usados no screens.rpy
define gui.text_xpos = gui.dialogue_xpos
define gui.text_ypos = gui.dialogue_ypos
define gui.text_width = gui.dialogue_width
define gui.text_xalign = gui.dialogue_text_xalign

## Input
define gui.input_xpos = 0
define gui.input_ypos = 0
define gui.input_xalign = 0.0

## Layout do menu principal
define gui.main_menu_background = "gui/main_menu.png"
define gui.game_menu_background = "gui/game_menu.png"

## Botões
define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(6, 6, 6, 6)
define gui.button_tile = False
define gui.button_text_font = gui.interface_text_font
define gui.button_text_size = gui.interface_text_size
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color
define gui.button_text_xalign = 0.0

## Input
define gui.input_height = None
define gui.input_borders = Borders(6, 6, 6, 6)
define gui.input_text_color = gui.text_color

## Scrollbar
define gui.scrollbar_size = 12
define gui.scrollbar_tile = False
define gui.scrollbar_borders = Borders(6, 6, 6, 6)

## Barra de Slider
define gui.slider_size = 38
define gui.slider_borders = Borders(4, 6, 4, 6)

## Caixa de Seleção
define gui.choice_button_width = 1185
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(150, 8, 150, 8)
define gui.choice_button_text_font = gui.text_font
define gui.choice_button_text_size = gui.text_size
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_idle_color = "#9999bb"
define gui.choice_button_text_hover_color = "#00ffff"
define gui.choice_button_text_insensitive_color = "#444455"
define gui.choice_spacing = 22

## Slot de save
define gui.slot_button_width = 414
define gui.slot_button_height = 309
define gui.slot_button_borders = Borders(15, 15, 15, 15)
define gui.slot_button_text_size = 14
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.idle_color
define gui.slot_button_text_selected_idle_color = gui.selected_color
define gui.slot_button_text_selected_hover_color = gui.hover_color
define gui.slot_text_size = 14

## Fileslot
define gui.file_slot_cols = 3
define gui.file_slot_rows = 3

## Fileslot
define config.save_directory = "simulacrum_protocol"

## Áudio
define config.has_sound = True
define config.has_music = True
define config.has_voice = True

## Transições
define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.intra_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = None

## Janela de diálogo
define config.window = "auto"

## Frames
define gui.frame_borders = Borders(6, 6, 6, 6)
define gui.confirm_frame_borders = Borders(60, 60, 60, 60)
define gui.frame_tile = False

## Positioning
define gui.navigation_xpos = 60
define gui.skip_ypos = 15
define gui.notify_ypos = 68
define gui.navigation_spacing = 6
define gui.pref_spacing = 15
define gui.pref_button_spacing = 0
define gui.page_spacing = 0
define gui.slot_spacing = 15

## Bar tile
define gui.bar_tile = False
define gui.bar_borders = Borders(6, 6, 6, 6)
define gui.vbar_borders = Borders(6, 6, 6, 6)
define gui.vscrollbar_borders = Borders(6, 6, 6, 6)
define gui.unscrollable = "hide"

## History
define gui.history_height = 210
define gui.history_name_xpos = 233
define gui.history_name_ypos = 0
define gui.history_name_width = 233
define gui.history_name_xalign = 1.0
define gui.history_text_xpos = 255
define gui.history_text_ypos = 3
define gui.history_text_width = 1110
define gui.history_text_xalign = 0.0

## Build
init python:
    build.classify("**~", None)
    build.classify("**.bak", None)
    build.classify("**/.**", None)
    build.classify("**/#**", None)
    build.classify("**/thumbs.db", None)
    build.classify("**.rpy", None)
    build.classify("**.rpym", None)
    build.classify("**.rpymc", None)
    build.classify("**.png", None)
    build.classify("**.jpg", None)
    build.classify("**.jpeg", None)
    build.classify("**.webp", None)
    build.classify("**.mp3", None)
    build.classify("**.ogg", None)
    build.classify("**.opus", None)
    build.classify("**.mp4", None)
    build.classify("**.webm", None)
    build.classify("game/**.png", "image")
    build.classify("game/**.jpg", "image")
    build.classify("game/**.jpeg", "image")
    build.classify("game/**.webp", "image")
    build.classify("game/**.mp3", "audio")
    build.classify("game/**.ogg", "audio")
    build.classify("game/**.opus", "audio")
    build.classify("game/**.mp4", "video")
    build.classify("game/**.webm", "video")
    build.classify("**", None)

## Versão
define build.version = "0.1.0"
