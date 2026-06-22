## replay_labels.rpy — Labels de Replay para o Gallery
## Cada cena replayável tem seu próprio label

## ============================================================
## REPLAY: Introdução de Elena
## ============================================================

label replay_elena_intro:
    scene bg quarto_dante with dissolve
    
    show elena costas at center
    with dissolve
    
    pause 1.0
    
    e "Você é o novo investigador?"
    
    "Sim."
    
    e "Dante não me disse nada sobre você."
    
    "Dante não precisava te dizer nada."
    "Ele estava ocupado... morrendo."
    
    pause 1.0
    
    e "Você é direto. Gosto disso."
    
    pause 0.5
    
    e "Mas saiba uma coisa:"
    e "Eu não matei meu marido."
    e "E não vou te impedir de descobrir a verdade."
    
    pause 0.5
    
    e "Mas também não vou te ajudar."
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Contato Físico
## ============================================================

label replay_contato_fisico:
    scene bg quarto_dante
    
    "Preciso fazer um teste de condutividade."
    "Isso vai exigir... contato físico."
    
    e "Um teste?"
    
    e "Que tipo de contato?"
    
    "O tipo que envolve suas mãos."
    "E talvez... um pouco mais."
    
    pause 0.5
    
    e "Suas mãos são frias."
    e "Você sente frio?"
    
    "Não. Eu sinto... dados."
    
    pause 0.5
    
    "Um glitch aparece no pulso de Elena."
    "Código binário: 01001011"
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Investigar Quarto
## ============================================================

label replay_investigar_quarto:
    scene bg quarto_dante
    
    "Você olha ao redor do quarto."
    
    "Detalhes do ambiente:"
    "- Fotos de Dante e Elena na parede"
    "- Computador ligado em um canto"
    "- Garrafas de vinho sobre a mesa"
    "- Cortinas balançando com o vento"
    
    pause 0.5
    
    "Um glitch aparece na moldura de uma foto."
    "Código binário: 00101110"
    
    pause 0.5
    
    "Dante Vane."
    "O homem que tinha tudo."
    "E que perdeu tudo."
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Calibração Física
## ============================================================

label replay_calibracao_fisica:
    scene bg quarto_dante
    
    "O Proxy continua o contato físico."
    "Suas mãos percorrem os braços de Elena."
    
    e "Isso está ficando..."
    
    pause 0.5
    
    e "Mais intenso."
    
    "A Sincronia está subindo."
    "Isso é normal."
    
    e "Normal?"
    
    "Elena ri suavemente."
    
    e "Nada disso é normal."
    
    "Circuitos começam a brilhar sob a pele de Elena."
    
    "Um glitch médio aparece."
    "Código binário: 00110101"
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Memórias Superficiais
## ============================================================

label replay_memorias:
    scene bg quarto_dante
    
    "O Proxy acessa memórias superficiais de Elena."
    
    "TELA: Flashbacks rápidos"
    "- Elena em uma festa de gala"
    "- Elena assinando documentos"
    "- Elena em um restaurante caro"
    "- Elena argumentando com Dante"
    
    "Um glitch aparece em um flash de memória."
    "Código binário: 10010110"
    
    pause 0.5
    
    "Elena tinha uma vida dupla."
    "Por fora, a esposa perfeita."
    "Por dentro..."
    
    pause 0.5
    
    "Por dentro, ela estava tramando algo."
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Testar Limites
## ============================================================

label replay_limites:
    scene bg quarto_dante
    
    "O Proxy força a Sincronia."
    
    "A tela começa a tremer"
    "Glitches massivos aparecem"
    
    "Cuidado, Proxy!"
    "Você está forçando demais!"
    
    e "O que está acontecendo?"
    
    "A simulação está instável."
    "Preciso desacelerar."
    
    pause 1.0
    
    "Um glitch grande aparece."
    "Código binário: 00011101"
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Continuar Calibração
## ============================================================

label replay_continuar:
    scene bg quarto_dante
    
    "O Proxy continua a calibração."
    "Contato mais intenso com Elena."
    
    e "Você é diferente dos outros."
    
    "Outros?"
    
    e "Outros investigadores."
    e "Outros que tentaram acessar minha mente."
    
    pause 0.5
    
    e "Eles eram frios."
    e "Calculistas."
    
    e "Mas você..."
    
    pause 0.5
    
    e "Você sente algo."
    e "Eu posso sentir."
    
    "Os glitches são agora constantes."
    "Circuitos brilham intensamente sob a pele de Elena."
    
    "Um glitch grande aparece."
    "Código binário: 10100101"
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Forçar até 75%
## ============================================================

label replay_forcar_75:
    scene bg quarto_dante
    
    "O Proxy força a Sincronia."
    
    "A tela CAI"
    "Glitches massivos"
    "Áudio distorcido"
    
    "PROXY! Você está forçando demais!"
    
    e "O que está acontecendo?!"
    
    "A simulação está colapsando!"
    
    pause 1.0
    
    "Glitches lendários aparecem"
    "Código binário: 01000111"
    
    "Você encontrou o segundo fragmento da chave."
    
    pause 0.5
    
    "Agora tenha cuidado."
    "Falta pouco para o colapso."
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Confessar para Elena
## ============================================================

label replay_confessar:
    scene bg quarto_dante
    
    "O Proxy decide ser honesto."
    
    "Elena."
    "Eu preciso te contar algo."
    
    e "O quê?"
    
    "Isso não é real."
    "Nós não estamos realmente aqui."
    "Isso é uma simulação."
    
    pause 1.0
    
    e "Eu sei."
    
    "Você... sabe?"
    
    e "Eu sempre soube."
    
    pause 0.5
    
    e "Eu sou uma construção da sua mente."
    e "Mas isso não muda o que sinto."
    
    pause 0.5
    
    e "E o que sinto é real."
    
    "Um glitch emocional aparece"
    "Código binário: 11010011"
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Clímax 100%
## ============================================================

label replay_climax:
    scene bg quarto_dante
    
    "A Sincronia atinge 100%."
    
    "A tela está instável"
    "Glitches por toda parte"
    "Áudio distorcido"
    
    e "Está acabando?"
    
    "Sim."
    "A Sincronia está no máximo."
    
    e "Antes que acabe..."
    e "Eu quero te dizer algo."
    
    pause 0.5
    
    e "Você é o investigador mais humano que já tive."
    e "Mesmo que tudo isso seja uma mentira."
    
    pause 0.5
    
    e "Obrigada."
    
    pause 1.0
    
    "A TELA CAI COMPLETAMENTE"
    "CÓDIGO DE ERRO POR TODA PARTE"
    "ÁUDIO: alarmes, glitches, distorção"
    
    "PROXY! SAIA AGORA!"
    
    $ renpy.end_replay()

## ============================================================
## REPLAY: Plot Twist Final
## ============================================================

label replay_plot_twist:
    scene black
    
    "Silêncio por 3 segundos."
    
    scene bg terminal_real with dissolve
    
    "O Proxy abre os olhos no mundo real."
    
    "Está tudo diferente."
    "Sujeira, poeira, luzes fracas"
    "Dias se passaram."
    
    "Voltei."
    "Mas algo está errado."
    
    pause 0.5
    
    "O Proxy olha ao redor."
    
    "No chão, ao lado da cadeira"
    "Dante Vane está morto"
    "Morto há dias"
    
    "Dante."
    "Ele está aqui."
    "Morto."
    
    pause 0.5
    
    "Mas como?"
    "Ele estava na simulação."
    "Ele era o cliente."
    
    pause 0.5
    
    "Ou... não era?"
    
    "O telefone do Proxy toca"
    
    "TELA: Chamada de Elena Vane"
    
    "O Proxy atende"
    
    e "Eu sei o que você fez."
    
    "Elena?"
    
    e "Eu sei o que você fez com meu marido."
    
    "Eu não fiz nada."
    
    e "Mentira."
    e "Eu tenho provas."
    
    pause 0.5
    
    e "Eu vou te encontrar."
    e "E quando eu encontrar..."
    
    pause 1.0
    
    e "Você vai pagar."
    
    "CORTA A LIGAÇÃO"
    
    "TELA: Notificação de mensagem"
    "IMAGEM: Foto do Proxy, anos mais jovem"
    "Com um uniforme militar"
    "Que ele não se lembra de ter usado"
    
    "Essa foto."
    "Esse uniforme."
    "Eu não me lembro."
    
    pause 0.5
    
    "O que está acontecendo?"
    
    "TELA: KAELITH aparece no holograma"
    
    "Parabéns, Proxy."
    "Você completou a missão."
    
    "Kaelith? O que está acontecendo?"
    
    "Dante me contratou."
    "Para roubar sua própria fortuna."
    
    pause 0.5
    
    "E você foi a ferramenta perfeita."
    
    "O quê?"
    
    "Dante não está morto por acidente."
    "Ele orquestrou tudo isso."
    
    pause 0.5
    
    "Mas... por quê?"
    
    "Porque ele queria desaparecer."
    "E para isso, ele precisava de um bode expiatório."
    
    pause 0.5
    
    "E você é o bode expiatório."
    
    pause 0.5
    
    "A polícia está a caminho."
    "Elena já ligou para eles."
    
    pause 0.5
    
    "Você tem 5 minutos antes de chegarem."
    
    "Kaelith... me ajude."
    
    "Por quê eu faria isso?"
    
    pause 0.5
    
    "Eu sou uma IA, Proxy."
    "Eu não tenho lealdade."
    "Eu tenho... interesses."
    
    pause 0.5
    
    "E no momento,"
    "meu interesse é te ver preso."
    
    pause 1.0
    
    "Tudo faz sentido agora."
    "A simulação."
    "Elena."
    "Dante."
    "Tudo era uma armadilha."
    
    pause 0.5
    
    "E eu caí direto nela."
    
    pause 2.0
    
    scene black
    
    "GAME OVER"
    
    pause 1.0
    
    "Ou... é só o começo?"
    
    pause 2.0
    
    $ renpy.end_replay()
