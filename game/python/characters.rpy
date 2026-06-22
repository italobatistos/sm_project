## Definições dos personagens

## Cores dos personagens
define kaelith_color = "#00d4ff"
define elena_color = "#ff3366"
define proxy_color = "#cccccc"
define dante_color = "#888888"

## Definições dos personagens
define k = Character(
    "Kaelith",
    color=kaelith_color,
    who_font="gui/font.ttf",
    who_bold=True,
    what_color="#ccccdd",
    what_italic=False,
    what_font="gui/font.ttf"
)

define e = Character(
    "Elena",
    color=elena_color,
    who_font="gui/font.ttf",
    who_bold=True,
    what_color="#ffcccc",
    what_italic=False,
    what_font="gui/font.ttf"
)

define p = Character(
    "Proxy",
    color=proxy_color,
    who_font="gui/font.ttf",
    who_bold=False,
    what_color="#cccccc",
    what_italic=True,
    what_font="gui/font.ttf"
)

define d = Character(
    "Dante",
    color=dante_color,
    who_font="gui/font.ttf",
    who_bold=False,
    what_color="#aaaaaa",
    what_italic=False,
    what_font="gui/font.ttf"
)

## Narrador (sem nome)
define narrator = Character(
    None,
    what_color="#ccccdd",
    what_font="gui/font.ttf"
)

## Narrador com formatação especial (código/terminal)
define terminal = Character(
    None,
    what_color="#00ff00",
    what_font="gui/mono.ttf",
    what_size=18
)

## Sistema (mensagens de interface)
define sistema = Character(
    None,
    what_color="#00d4ff",
    what_font="gui/font.ttf",
    what_size=20
)
