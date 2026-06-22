## screens.rpy — Estilos e telas base do Simulacrum Protocol
## As telas de UI principais estão em screens_avancadas.rpy

## Tela de jogo (usada como overlay durante o jogo)
screen game_menu():
    tag menu

    add gui.game_menu_background

    hbox xalign 0.5 yalign 0.95 spacing 20:
        textbutton _("Salvar") action ShowMenu("save") xalign 0.5
        textbutton _("Carregar") action ShowMenu("load") xalign 0.5
        textbutton _("Opções") action ShowMenu("preferences") xalign 0.5
        textbutton _("Menu Principal") action MainMenu() xalign 0.5

## Tela de gltiches clicáveis
screen glitch_finder():

    imagebutton:
        pos (400, 300)
        idle "glitch_1.png"
        hover "glitch_1_hover.png"
        action [SetVariable("fragmento_encontrado", True), Hide("glitch_finder")]
        sensitive True

    imagebutton:
        pos (1200, 400)
        idle "glitch_2.png"
        hover "glitch_2_hover.png"
        action [SetVariable("fragmento_encontrado", True), Hide("glitch_finder")]
        sensitive True

    timer 5.0 action Hide("glitch_finder")

## Tela de notificação
screen notification(mensagem):
    frame:
        xalign 0.5 yalign 0.1
        xsize 600
        background "#1a1a2e"

        text "[mensagem]" size 24 color "#00d4ff" xalign 0.5

    timer 3.0 action Hide("notification")

## Tela de dialogue
screen say(who, what):
    style_prefix "say"

    window:
        id "window"

        if who is not None:
            window:
                id "namebox"
                style "namebox"
                text who id "who"

        text what id "what"

    if who is None:
        window:
            xalign 0.5
            xfill True
            yalign gui.textbox_yalign
            yfill True

            text what:
                xalign 0.5
                xsize gui.text_width
                ypos gui.text_ypos

## ============================================================
## ESTILOS
## ============================================================

style menu_button:
    xsize 380
    ysize 60
    background "#0d0d1a"
    hover_background "#0a1a2a"
    insensitive_background "#222233"

style menu_button_text:
    size 26
    color "#556688"
    hover_color "#00ffff"
    selected_color "#00d4ff"
    insensitive_color "#333344"
    xalign 0.5
    yalign 0.5

style window:
    xalign 0.5
    xfill True
    yalign gui.textbox_yalign
    yfill True
    background "gui/textbox.png"

style namebox:
    xpos gui.name_xpos
    xanchor gui.name_xalign
    xsize gui.namebox_width
    ypos gui.name_ypos
    ysize gui.namebox_height
    background Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile)
    padding gui.namebox_borders.padding

style say_label:
    properties gui.text_properties("name", accent=True)
    xalign gui.name_xalign
    yalign 0.5

style say_dialogue:
    properties gui.text_properties("dialogue")
    xpos gui.text_xpos
    xanchor gui.text_xalign
    xsize gui.text_width
    ypos gui.text_ypos

style say_thought:
    is say_dialogue
    properties gui.text_properties("thought")

style input:
    xpos gui.input_xpos
    xanchor gui.input_xalign
    ypos gui.input_ypos

style input_prompt:
    xalign gui.input_xalign
    properties gui.text_properties("input_prompt")

style input_text:
    properties gui.text_properties("input")

style hyperlink_text:
    properties gui.text_properties("hyperlink")
    hover_color gui.hover_color

style button_text:
    properties gui.text_properties("button")
    xalign 0.5

style label_text:
    properties gui.text_properties("label")

style notify_text:
    properties gui.text_properties("notify")

style slot_time_text:
    size gui.slot_text_size
    color gui.idle_color
    yalign 1.0

style slot_name_text:
    size gui.slot_text_size
    color gui.selected_color
    yalign 1.0

style slot_description_text:
    size gui.slot_text_size
    color gui.idle_color
    yalign 1.0

style page_label_text:
    text_align 0.5
    layout "subtitle"
    hover_color gui.hover_color

style page_label:
    xpadding 75
    ypadding 5

style page_button_text:
    properties gui.text_properties("button")

style radio_button:
    properties gui.button_properties("radio_button")
    background "gui/radio_[prefix_]button.png"

style radio_button_text:
    properties gui.text_properties("radio_button")

style check_button:
    properties gui.button_properties("check_button")
    background "gui/check_[prefix_]button.png"

style check_button_text:
    properties gui.text_properties("check_button")

style confirm_frame:
    background Frame("gui/frame.png", gui.confirm_frame_borders, tile=gui.frame_tile)
    padding gui.confirm_frame_borders.padding
    xalign .5
    yalign .5

style yes_button:
    properties gui.button_properties("yes_button")

style yes_button_text:
    properties gui.text_properties("yes_button")

style no_button:
    properties gui.button_properties("no_button")

style no_button_text:
    properties gui.text_properties("no_button")

style navigation_frame:
    xsize 420
    yfill True

style help_button:
    properties gui.button_properties("help_button")
    xmargin 12

style help_button_text:
    properties gui.text_properties("help_button")

style help_label:
    xsize 375
    right_padding 30

style help_label_text:
    size gui.text_size
    xalign 1.0
    text_align 1.0

style help_text:
    size gui.text_size

style about_label:
    xsize 250

style about_label_text:
    size gui.label_text_size
    xalign 0.5
    text_align 0.5

style about_text:
    text_align 0.5
    xmargin 30
