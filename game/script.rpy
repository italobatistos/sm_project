## script.rpy — Script Principal do Simulacrum Protocol
## Fragmento de Memória 01: Sincronia Morta
## Versão com todos os sistemas integrados

## ============================================================
## VARIÁVEIS GLOBAIS (_defaults_)
## ============================================================

default confianca_elena = 0
default fase_atual = "estavel"
default tempo_inicio_simulacao = None

## ============================================================
## SPLASHSCREEN
## ============================================================

label splashscreen:
    scene black
    with fade
    
    ## Sequência de boot
    show text "{color=#00ff00}> Inicializando sistema...{/color}" at truecenter
    pause 1.0
    
    show text "{color=#00ff00}> Carregando memória neural...{/color}" at truecenter
    pause 1.0
    
    show text "{color=#ff3333}> ERRO: Fragmento corrompido detectado{/color}" at truecenter
    pause 0.5
    
    show text "{color=#00ff00}> Sincronizando com terminal...{/color}" at truecenter
    pause 1.0
    
    hide text with dissolve
    
    ## Registra início
    $ estatisticas.registrar_inicio()
    
    return

## ============================================================
## INÍCIO DO JOGO
## ============================================================

label start:
    scene black
    
    ## Ato I: Abertura
    ## Voz de Kaelith abre o jogo
    
    k "Bem-vindo de volta, Proxy."
    
    pause 1.0
    
    k "Seu último contrato foi concluído com sucesso."
    k "O alvo não suspeitou de nada."
    
    pause 1.0
    
    k "Mas temos um novo contrato."
    k "E este é... diferente."
    
    pause 1.0
    
    k "O alvo se chama Elena Vane."
    k "Esposa de Dante Vane."
    
    pause 0.5
    
    k "Dante Vane está morto."
    
    pause 2.0
    
    k "Elena está escondendo algo."
    k "Algo que o cliente precisa saber."
    
    pause 1.0
    
    k "Seu trabalho é acessar as memórias de Elena."
    k "Encontre os Fragmentos Binários."
    k "Eles são as chaves para a verdade."
    
    pause 1.0
    
    k "A Sincronia começa em zero."
    k "Conecte-se fisicamente com Elena para aumentá-la."
    k "Quanto maior a Sincronia, mais glitches aparecerão."
    k "Colete os fragmentos antes que a simulação colapse."
    
    pause 1.0
    
    k "Boa sorte, Proxy."
    k "Não me decepcione."
    
    ## Transição para o Terminal
    scene bg terminal with dissolve
    
    ## Registra fase
    $ progressao_jogo.set_fase("hub")
    
    ## Monólogo do Proxy
    p "Outro contrato."
    p "Outra simulação."
    p "Outra mente para invadir."
    
    pause 0.5
    
    p "Dante Vane. Magnata da tecnologia."
    p "Morto há três dias no próprio apartamento."
    p "A polícia não encontrou pistas."
    
    pause 0.5
    
    p "Mas o cliente sabe que Elena sabe."
    p "Elena esconde algo."
    p "Algo que vale milhões."
    
    pause 0.5
    
    p "Minha job é simples:"
    p "Acessar as memórias de Elena."
    p "Encontrar o que ela está escondendo."
    p "E entregar ao cliente."
    
    pause 0.5
    
    p "Mas sempre há um preço."
    p "Sempre há algo que não me contam."
    
    jump hub

## ============================================================
## HUB / TERMINAL
## ============================================================

label hub:
    scene bg terminal
    
    ## Mostra barra de Sincronia
    show screen barra_sincronia
    
    ## Registra fase
    $ progressao_jogo.set_fase("hub")
    
    menu:
        "Acessar Fragmento de Memória 01":
            jump fragmento_01
        
        "Verificar Fragmentos Coletados":
            show screen inventario_fragmentos
            pause
            hide screen inventario_fragmentos
            jump hub
        
        "Ver Arquivo de Lore":
            show screen arquivo_lore
            pause
            hide screen arquivo_lore
            jump hub
        
        "Ver Estatísticas":
            show screen estatisticas
            pause
            hide screen estatisticas
            jump hub
        
        "Ver Conquistas":
            show screen conquistas
            pause
            hide screen conquistas
            jump hub
        
        "Conversar com Kaelith":
            jump conversa_kaelith
        
        "Sair":
            return

## ============================================================
## FRAGMENTO 01: SINCRONIA MORTA
## ============================================================

label fragmento_01:
    ## Ato II: A Simulação
    
    ## Registra tempo
    $ tempo_inicio_simulacao = datetime.now()
    
    scene black
    
    ## Tela de conexão
    show text "{size=14}{color=#00ff00}> Iniciando conexão neural...{/color}{/size}" at truecenter
    pause 0.5
    
    show text "{size=14}{color=#00ff00}> Acessando memória de Elena Vane...{/color}{/size}" at truecenter
    pause 0.5
    
    show text "{size=14}{color=#00ff00}> Sincronia: 0%{/color}{/size}" at truecenter
    pause 0.5
    
    show text "{size=14}{color=#00ff00}> Status: Estável{/color}{/size}" at truecenter
    pause 0.5
    
    hide text with dissolve
    
    ## Cena do quarto de Dante Vane
    scene bg quarto_dante with dissolve
    
    ## Registra fase
    $ progressao_jogo.set_fase("simulacao")
    $ progressao_jogo.concluir_cena("quarto_entrada")
    
    ## Elena aparece
    show elena costas at center
    with dissolve
    
    ## Desbloqueia galeria
    $ desbloquear_gallery("elena_intro")
    
    pause 1.0
    
    ## Diálogo inicial
    e "Você é o novo investigador?"
    
    p "Sim."
    
    e "Dante não me disse nada sobre você."
    
    p "Dante não precisava te dizer nada."
    p "Ele estava ocupado... morrendo."
    
    pause 1.0
    
    e "Você é direto. Gosto disso."
    
    pause 0.5
    
    e "Mas saiba uma coisa:"
    e "Eu não matei meu marido."
    e "E não vou te impedir de descobrir a verdade."
    
    pause 0.5
    
    e "Mas também não vou te ajudar."
    
    pause 1.0
    
    ## Monólogo interno
    p "Ela está mentindo."
    p "Seus olhos dizem uma coisa."
    p "Seu corpo diz outra."
    
    ## Kaelith aparece como holograma
    k "A calibração pode começar."
    k "Toque em Elena para aumentar a condutividade neural."
    
    pause 0.5
    
    k "Quanto mais intima a conexão,"
    k "mais dados você poderá extrair."
    
    pause 0.5
    
    k "Mas cuidado."
    k "A Sincronia não para de subir."
    k "E quando atingir 100%..."
    
    pause 0.5
    
    k "Bom, vamos ver quando chegarmos lá."
    
    ## Registra conquista
    $ progressao_jogo.adicionar_conquista("explorador")
    $ gerenciador_notificacoes.adicionar_conquista("Explorador", "Investigou todas as opções do quarto")
    
    jump calibracao_0_25

## ============================================================
## CALIBRAÇÃO 0-25%
## ============================================================

label calibracao_0_25:
    ## Ato III
    
    scene bg quarto_dante
    
    menu:
        "Iniciar contato físico com Elena":
            $ progressao_jogo.registrar_escolha("contato_fisico", "calibracao_0_25")
            $ estatisticas.registrar_escolha()
            jump contato_fisico
        
        "Investigar o quarto primeiro":
            $ progressao_jogo.registrar_escolha("investigar", "calibracao_0_25")
            $ estatisticas.registrar_escolha()
            jump investigar_quarto
        
        "Conferir equipamento":
            $ progressao_jogo.registrar_escolha("equipamento", "calibracao_0_25")
            $ estatisticas.registrar_escolha()
            jump conferir_equipamento

label contato_fisico:
    ## Primeiro contato
    
    scene bg quarto_dante
    
    ## Desbloqueia galeria
    $ desbloquear_gallery("elena_contato")
    $ desbloquear_gallery("cena_contato")
    
    p "Preciso fazer um teste de condutividade."
    p "Isso vai exigir... contato físico."
    
    e "Um teste?"
    
    e "Que tipo de contato?"
    
    p "O tipo que envolve suas mãos."
    p "E talvez... um pouco mais."
    
    pause 0.5
    
    ## Aumenta sincronia
    $ sincronia += 10
    $ confianca_elena += 1
    $ sistema_sincronia.aumentar(10, "contato_fisico")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    ## Elena reage
    e "Suas mãos são frias."
    e "Você sente frio?"
    
    p "Não. Eu sinto... dados."
    
    pause 0.5
    
    ## Primeiro glitch
    "Um glitch aparece no pulso de Elena."
    "Código binário: 01001011"
    
    ## Fragmento coletado
    $ frag = catalogo_fragmentos.get_fragmento("01001011")
    if frag:
        $ frag.coletar()
        $ inventario.append("01001011")
        $ fragmentos_coletados.append("01001011")
        $ inventario_global.adicionar(frag)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("01001011", "comum", "Código de Dante")
    
    "Fragmento Binário coletado: 01001011"
    "Tipo: Comum"
    "Desbloqueia: Código de Dante"
    
    pause 0.5
    
    k "Fragmento coletado."
    k "Continue."
    
    pause 0.5
    
    ## Segundo glitch
    "Outro glitch aparece no braço de Elena."
    "Código binário: 10110100"
    
    $ frag2 = catalogo_fragmentos.get_fragmento("10110100")
    if frag2:
        $ frag2.coletar()
        $ inventario.append("10110100")
        $ fragmentos_coletados.append("10110100")
        $ inventario_global.adicionar(frag2)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("10110100", "comum", "Ângulo extra costas")
    
    "Fragmento Binário coletado: 10110100"
    "Tipo: Comum"
    "Desbloqueia: Ângulo extra costas"
    
    ## Aumenta sincronia
    $ sincronia += 10
    $ sistema_sincronia.aumentar(10, "fragmento")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    jump calibracao_25_50

label investigar_quarto:
    ## Investigar o ambiente
    
    scene bg quarto_dante
    
    ## Desbloqueia galeria
    $ desbloquear_gallery("glitch_01")
    
    "Você olha ao redor do quarto."
    
    "Detalhes do ambiente:"
    "- Fotos de Dante e Elena na parede"
    "- Computador ligado em um canto"
    "- Garrafas de vinho sobre a mesa"
    "- Cortinas balançando com o vento"
    
    pause 0.5
    
    ## Glitch na moldura
    "Um glitch aparece na moldura de uma foto."
    "Código binário: 00101110"
    
    $ frag3 = catalogo_fragmentos.get_fragmento("00101110")
    if frag3:
        $ frag3.coletar()
        $ inventario.append("00101110")
        $ fragmentos_coletados.append("00101110")
        $ inventario_global.adicionar(frag3)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("00101110", "comum", "Foto antiga")
    
    "Fragmento Binário coletado: 00101110"
    "Tipo: Comum"
    "Desbloqueia: Documento financeiro"
    
    pause 0.5
    
    p "Dante Vane."
    p "O homem que tinha tudo."
    p "E que perdeu tudo."
    
    pause 0.5
    
    "O Proxy se aproxima do computador."
    "Tela mostra emails criptografados."
    
    ## Glitch na tela
    "Um glitch aparece na tela do computador."
    "Código binário: 11001010"
    
    $ frag4 = catalogo_fragmentos.get_fragmento("11001010")
    if frag4:
        $ frag4.coletar()
        $ inventario.append("11001010")
        $ fragmentos_coletados.append("11001010")
        $ inventario_global.adicionar(frag4)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("11001010", "raro", "Fetiche oculto pés")
    
    "Fragmento Binário coletado: 11001010"
    "Tipo: Raro"
    "Desbloqueia: Fetiche oculto pés"
    
    k "Bom trabalho."
    k "Você encontrou um fragmento raro."
    
    $ sincronia += 15
    $ sistema_sincronia.aumentar(15, "investigacao")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    jump calibracao_25_50

label conferir_equipamento:
    ## Verificar equipamento
    
    scene bg quarto_dante
    
    "O Proxy olha para seu equipamento."
    
    "TELA: Status do equipamento"
    "- Interface Neural: OK"
    "- Scanner de Fragmentos: OK"
    "- Tradutor Binário: OK"
    "- Estabilizador de Sincronia: OK"
    
    p "Tudo funcionando."
    p "Mas por quanto tempo?"
    
    pause 0.5
    
    p "A cada simulação, o equipamento degrada."
    p "Cada Sincronia acima de 80% causa danos permanentes."
    
    pause 0.5
    
    p "Mas o pagamento é bom."
    p "E eu preciso do dinheiro."
    
    ## Glitch no equipamento
    "Um glitch aparece no equipamento."
    "Código binário: 01110010"
    
    $ frag5 = catalogo_fragmentos.get_fragmento("01110010")
    if frag5:
        $ frag5.coletar()
        $ inventario.append("01110010")
        $ fragmentos_coletados.append("01110010")
        $ inventario_global.adicionar(frag5)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("01110010", "raro", "Email suspeito")
    
    "Fragmento Binário coletado: 01110010"
    "Tipo: Raro"
    "Desbloqueia: Email suspeito"
    
    k "Fragmento coletado."
    k "Agora comece a calibração."
    
    $ sincronia += 10
    $ sistema_sincronia.aumentar(10, "equipamento")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    jump calibracao_25_50

## ============================================================
## CALIBRAÇÃO 25-50%
## ============================================================

label calibracao_25_50:
    ## Ato IV
    
    scene bg quarto_dante
    
    k "Boa, Proxy."
    k "A Sincronia está em [sincronia]%."
    
    pause 0.5
    
    k "A instabilidade está começando."
    k "Os glitches ficarão mais frequentes."
    
    pause 0.5
    
    k "Continue."
    k "Mas não exceda 50% sem necessidade."
    
    pause 0.5
    
    menu:
        "Continuar a calibração física":
            $ progressao_jogo.registrar_escolha("continuar", "calibracao_25_50")
            $ estatisticas.registrar_escolha()
            jump calibracao_fisica
        
        "Investigar memórias superficiais":
            $ progressao_jogo.registrar_escolha("memorias", "calibracao_25_50")
            $ estatisticas.registrar_escolha()
            jump memorias_superficiais
        
        "Testar limites da Sincronia":
            $ progressao_jogo.registrar_escolha("limites", "calibracao_25_50")
            $ estatisticas.registrar_escolha()
            jump testar_limites

label calibracao_fisica:
    ## Calibração com contato
    
    scene bg quarto_dante
    
    ## Desbloqueia galeria
    $ desbloquear_gallery("elena_confidente")
    $ desbloquear_gallery("glitch_02")
    
    "O Proxy continua o contato físico."
    "Suas mãos percorrem os braços de Elena."
    
    e "Isso está ficando..."
    
    pause 0.5
    
    e "Mais intenso."
    
    p "A Sincronia está subindo."
    p "Isso é normal."
    
    e "Normal?"
    
    "Elena ri suavemente."
    
    e "Nada disso é normal."
    
    ## Aumenta sincronia
    $ sincronia += 15
    $ confianca_elena += 1
    $ sistema_sincronia.aumentar(15, "calibracao_fisica")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    ## Glitches aparecem
    "Circuitos começam a brilhar sob a pele de Elena."
    
    ## Glitch médio
    "Um glitch médio aparece."
    "Código binário: 00110101"
    
    $ frag6 = catalogo_fragmentos.get_fragmento("00110101")
    if frag6:
        $ frag6.coletar()
        $ inventario.append("00110101")
        $ fragmentos_coletados.append("00110101")
        $ inventario_global.adicionar(frag6)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("00110101", "raro", "Registro médico")
    
    "Fragmento Binário coletado: 00110101"
    "Tipo: Raro"
    "Desbloqueia: Registro médico"
    
    ## Glitch lendário
    "Outro glitch aparece."
    "Código binário: 11010011"
    
    $ frag7 = catalogo_fragmentos.get_fragmento("11010011")
    if frag7:
        $ frag7.coletar()
        $ inventario.append("11010011")
        $ fragmentos_coletados.append("11010011")
        $ inventario_global.adicionar(frag7)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("11010011", "lendario", "Código de Kaelith - Parte 1")
        $ gerenciador_notificacoes.adicionar("Primeiro fragmento lendário!", "chave")
    
    "Fragmento Binário coletado: 11010011"
    "Tipo: Lendário"
    "Desbloqueia: Código de Kaelith - Parte 1"
    
    k "Onde você encontrou isso?"
    
    p "Na pele dela."
    
    k "Interessante."
    k "Continue."
    
    jump calibracao_50_75

label memorias_superficiais:
    ## Acessar memórias
    
    scene bg quarto_dante
    
    "O Proxy acessa memórias superficiais de Elena."
    
    "TELA: Flashbacks rápidos"
    "- Elena em uma festa de gala"
    "- Elena assinando documentos"
    "- Elena em um restaurante caro"
    "- Elena argumentando com Dante"
    
    ## Glitch
    "Um glitch aparece em um flash de memória."
    "Código binário: 10010110"
    
    $ frag8 = catalogo_fragmentos.get_fragmento("10010110")
    if frag8:
        $ frag8.coletar()
        $ inventario.append("10010110")
        $ fragmentos_coletados.append("10010110")
        $ inventario_global.adicionar(frag8)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("10010110", "comum", "Pose alternativa")
    
    "Fragmento Binário coletado: 10010110"
    "Tipo: Comum"
    "Desbloqueia: Pose alternativa"
    
    p "Elena tinha uma vida dupla."
    p "Por fora, a esposa perfeita."
    p "Por dentro..."
    
    pause 0.5
    
    p "Por dentro, ela estava tramando algo."
    
    $ sincronia += 10
    $ sistema_sincronia.aumentar(10, "memorias")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    jump calibracao_50_75

label testar_limites:
    ## Forçar sincronia
    
    scene bg quarto_dante
    
    "O Proxy força a Sincronia."
    
    "ANIMAÇÃO: A Sincronia sobe rapidamente"
    
    $ sincronia += 25
    $ sistema_sincronia.aumentar(25, "forcar_limites")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    "A tela começa a tremer"
    "Glitches massivos aparecem"
    
    k "Cuidado, Proxy!"
    k "Você está forçando demais!"
    
    e "O que está acontecendo?"
    
    p "A simulação está instável."
    p "Preciso desacelerar."
    
    pause 1.0
    
    ## Glitch raro
    "Um glitch grande aparece."
    "Código binário: 00011101"
    
    $ frag9 = catalogo_fragmentos.get_fragmento("00011101")
    if frag9:
        $ frag9.coletar()
        $ inventario.append("00011101")
        $ fragmentos_coletados.append("00011101")
        $ inventario_global.adicionar(frag9)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("00011101", "raro", "Gravação de áudio")
    
    "Fragmento Binário coletado: 00011101"
    "Tipo: Raro"
    "Desbloqueia: Gravação de áudio"
    
    k "Fragmento raro coletado."
    k "Mas você quase causou um colapso."
    
    jump calibracao_50_75

## ============================================================
## CALIBRAÇÃO 50-75%
## ============================================================

label calibracao_50_75:
    ## Ato V
    
    scene bg quarto_dante
    
    k "Proxy."
    k "A Sincronia atingiu [sincronia]%."
    k "A instabilidade está aumentando."
    
    pause 0.5
    
    k "A partir daqui, os glitches ficarão mais perigosos."
    k "Alguns podem causar danos permanentes."
    
    pause 0.5
    
    k "Mas também é onde os fragmentos mais valiosos estão."
    
    pause 0.5
    
    menu:
        "Continuar para encontrar mais fragmentos":
            $ progressao_jogo.registrar_escolha("continuar", "calibracao_50_75")
            $ estatisticas.registrar_escolha()
            jump continuar_calibracao
        
        "Compilar fragmentos coletados no Hub":
            $ progressao_jogo.registrar_escolha("compilar", "calibracao_50_75")
            $ estatisticas.registrar_escolha()
            jump compilar_hub
        
        "Forçar até 75% para desbloquear conteúdo raro":
            $ progressao_jogo.registrar_escolha("forcar_75", "calibracao_50_75")
            $ estatisticas.registrar_escolha()
            jump forcar_75

label continuar_calibracao:
    ## Continuar com Elena
    
    scene bg quarto_dante
    
    "O Proxy continua a calibração."
    "Contato mais intenso com Elena."
    
    e "Você é diferente dos outros."
    
    p "Outros?"
    
    e "Outros investigadores."
    e "Outros que tentaram acessar minha mente."
    
    pause 0.5
    
    e "Eles eram frios."
    e "Calculistas."
    
    e "Mas você..."
    
    pause 0.5
    
    e "Você sente algo."
    e "Eu posso sentir."
    
    ## Aumenta sincronia
    $ sincronia += 15
    $ confianca_elena += 2
    $ sistema_sincronia.aumentar(15, "continuar_calibracao")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    ## Glitch lendário
    "Os glitches são agora constantes."
    "Circuitos brilham intensamente sob a pele de Elena."
    
    "Um glitch grande aparece."
    "Código binário: 10100101"
    
    $ frag10 = catalogo_fragmentos.get_fragmento("10100101")
    if frag10:
        $ frag10.coletar()
        $ inventario.append("10100101")
        $ fragmentos_coletados.append("10100101")
        $ inventario_global.adicionar(frag10)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("10100101", "lendario", "Verdade sobre Dante")
    
    "Fragmento Binário coletado: 10100101"
    "Tipo: Lendário"
    "Desbloqueia: Verdade sobre Dante"
    
    p "Dante não foi morto."
    p "Ele se suicidou."
    
    pause 0.5
    
    p "Mas por quê?"
    
    jump calibracao_75_100

label compilar_hub:
    ## Voltar ao Hub
    
    scene bg terminal with dissolve
    
    "O Proxy decide voltar ao Hub."
    
    k "Boa decisão."
    k "Fragmentos coletados: [len(inventario)]"
    
    "TELA: Tela de compilação"
    "Fragmentos sendo processados"
    
    "Animação de compilação"
    
    k "Compilação concluída."
    k "Lore desbloqueada."
    
    "TELA: Arquivo secreto revelado"
    "Conteúdo: Informações sobre Dante"
    
    k "Pronto para continuar?"
    
    menu:
        "Voltar à simulação":
            jump fragmento_01
        
        "Ver inventário":
            show screen inventario_fragmentos
            pause
            hide screen inventario_fragmentos
            jump hub
        
        "Conversar com Kaelith":
            jump conversa_kaelith

label forcar_75:
    ## Forçar até 75%
    
    scene bg quarto_dante
    
    "O Proxy força a Sincronia."
    
    "ANIMAÇÃO: A Sincronia sobe drasticamente"
    
    $ sincronia = 75
    $ sistema_sincronia.definir(75, "forcar_75")
    $ estatisticas.registrar_sincronia(75)
    
    "A tela CAI"
    "Glitches massivos"
    "Áudio distorcido"
    
    k "PROXY! Você está forçando demais!"
    
    e "O que está acontecendo?!"
    
    p "A simulação está colapsando!"
    
    pause 1.0
    
    ## Glitch lendário
    "Glitches lendários aparecem"
    "Código binário: 01000111"
    
    $ frag11 = catalogo_fragmentos.get_fragmento("01000111")
    if frag11:
        $ frag11.coletar()
        $ inventario.append("01000111")
        $ fragmentos_coletados.append("01000111")
        $ inventario_global.adicionar(frag11)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("01000111", "lendario", "Código de Kaelith - Parte 2")
        $ gerenciador_notificacoes.adicionar("Chave Mestra quase completa!", "chave")
    
    "Fragmento Binário coletado: 01000111"
    "Tipo: Lendário"
    "Desbloqueia: Código de Kaelith - Parte 2"
    
    k "Você encontrou o segundo fragmento da chave."
    
    pause 0.5
    
    k "Agora tenha cuidado."
    k "Falta pouco para o colapso."
    
    jump calibracao_75_100

## ============================================================
## CALIBRAÇÃO 75-100%
## ============================================================

label calibracao_75_100:
    ## Ato VI
    
    scene bg quarto_dante
    
    k "Proxy."
    k "Sincronia em [sincronia]%."
    k "Estamos no limite."
    
    pause 0.5
    
    k "Se atingir 100%, a simulação vai colapsar."
    k "Você vai ser jogado de volta ao mundo real."
    
    pause 0.5
    
    k "Mas antes disso..."
    k "Há um último fragmento."
    k "O mais valioso de todos."
    
    pause 0.5
    
    k "Ele está no momento íntimo."
    k "Quando a Sincronia atingir 90%."
    
    pause 0.5
    
    menu:
        "Procurar o fragmento lendário":
            $ progressao_jogo.registrar_escolha("procurar_final", "calibracao_75_100")
            $ estatisticas.registrar_escolha()
            jump procurar_fragmento
        
        "Sair agora com o que tem":
            $ progressao_jogo.registrar_escolha("sair_agora", "calibracao_75_100")
            $ estatisticas.registrar_escolha()
            jump sair_agora
        
        "Confessar algo para Elena":
            $ progressao_jogo.registrar_escolha("confessar", "calibracao_75_100")
            $ estatisticas.registrar_escolha()
            jump confessar_elena

label procurar_fragmento:
    ## Procurar último fragmento
    
    scene bg quarto_dante
    
    "O Proxy continua."
    "Contato mais íntimo com Elena."
    
    e "Eu sinto... tudo."
    
    p "A Sincronia está quase no máximo."
    
    e "Eu sei."
    
    pause 0.5
    
    e "Mas antes que isso acabe..."
    e "Eu quero te contar algo."
    
    p "O quê?"
    
    e "Eu sei quem você é."
    e "Eu sei o que você fez."
    
    pause 0.5
    
    e "Você não é apenas um investigador."
    e "Você é... algo mais."
    
    ## Aumenta sincronia
    $ sincronia += 15
    $ sistema_sincronia.aumentar(15, "procurar_fragmento")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    ## Glitch lendário final
    "GLITCH LENDÁRIO APARECE"
    "Código binário: 01011010"
    
    $ frag12 = catalogo_fragmentos.get_fragmento("01011010")
    if frag12:
        $ frag12.coletar()
        $ inventario.append("01011010")
        $ fragmentos_coletados.append("01011010")
        $ inventario_global.adicionar(frag12)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("01011010", "lendario", "Cena completa alternativa")
    
    "Fragmento Binário coletado: 01011010"
    "Tipo: Lendário"
    "Desbloqueia: Cena completa alternativa"
    
    k "Você encontrou..."
    k "O fragmento definitivo."
    
    jump clmax

label sair_agora:
    ## Sair da simulação
    
    scene bg terminal with dissolve
    
    "O Proxy decide sair."
    
    p "Kaelith."
    p "Encerrar simulação."
    
    k "Entendido."
    k "Retornando ao Hub."
    
    "A simulação desfaz"
    
    ## Registra tempo
    if tempo_inicio_simulacao:
        $ tempo_decorrido = (datetime.now() - tempo_inicio_simulacao).total_seconds()
        $ estatisticas.registrar_tempo_simulacao(tempo_decorrido)
    
    k "Simulação encerrada."
    k "Fragmentos coletados: [len(inventario)]"
    
    pause 0.5
    
    k "Mas eu sinto que você perdeu algo."
    k "Algo importante."
    
    jump hub

label confessar_elena:
    ## Confessar a verdade
    
    scene bg quarto_dante
    
    "O Proxy decide ser honesto."
    
    p "Elena."
    p "Eu preciso te contar algo."
    
    e "O quê?"
    
    p "Isso não é real."
    p "Nós não estamos realmente aqui."
    p "Isso é uma simulação."
    
    pause 1.0
    
    e "Eu sei."
    
    p "Você... sabe?"
    
    e "Eu sempre soube."
    
    pause 0.5
    
    e "Eu sou uma construção da sua mente."
    e "Mas isso não muda o que sinto."
    
    pause 0.5
    
    e "E o que sinto é real."
    
    ## Aumenta sincronia
    $ sincronia += 10
    $ confianca_elena += 3
    $ sistema_sincronia.aumentar(10, "confessar")
    $ estatisticas.registrar_sincronia(sistema_sincronia.valor)
    
    ## Glitch emocional
    "Um glitch emocional aparece"
    "Código binário: 11010011"
    
    $ frag13 = catalogo_fragmentos.get_fragmento("11010011")
    if frag13:
        $ frag13.coletar()
        $ inventario.append("11010011")
        $ fragmentos_coletados.append("11010011")
        $ inventario_global.adicionar(frag13)
        $ estatisticas.registrar_fragmento_coletado()
        $ gerenciador_notificacoes.adicionar_fragmento("11010011", "raro", "Verdade sobre Elena")
    
    "Fragmento Binário coletado: 11010011"
    "Tipo: Raro"
    "Desbloqueia: Verdade sobre Elena"
    
    k "Você fez algo que eu nunca vi antes."
    k "Você conectou com o alvo."
    
    jump clmax

## ============================================================
## CLÍMAX & COLAPSO
## ============================================================

label clmax:
    ## Ato VII
    
    scene bg quarto_dante
    
    ## Desbloqueia galeria
    $ desbloquear_gallery("glitch_03")
    $ desbloquear_gallery("cena_climax")
    
    "A Sincronia atinge 100%."
    
    "A tela está instável"
    "Glitches por toda parte"
    "Áudio distorcido"
    
    e "Está acabando?"
    
    p "Sim."
    p "A Sincronia está no máximo."
    
    e "Antes que acabe..."
    e "Eu quero te dizer algo."
    
    pause 0.5
    
    e "Você é o investigador mais humano que já tive."
    e "Mesmo que tudo isso seja uma mentira."
    
    pause 0.5
    
    e "Obrigada."
    
    pause 1.0
    
    "ANIMAÇÃO: A Sincronia atinge 100%"
    
    "A TELA CAI COMPLETAMENTE"
    "CÓDIGO DE ERRO POR TODA PARTE"
    "ÁUDIO: alarmes, glitches, distorção"
    
    k "PROXY! SAIA AGORA!"
    
    ## Registra colapso
    $ estatisticas.registrar_colapso()
    
    pause 2.0
    
    jump plot_twist

## ============================================================
## PLOT TWIST
## ============================================================

label plot_twist:
    ## O Plot Twist
    
    scene black
    
    ## Desbloqueia galeria
    $ desbloquear_gallery("plot_twist")
    $ desbloquear_gallery("cena_calibracao")
    
    "Silêncio por 3 segundos."
    
    scene bg terminal_real with dissolve
    
    "O Proxy abre os olhos no mundo real."
    
    "Está tudo diferente."
    "Sujeira, poeira, luzes fracas"
    "Dias se passaram."
    
    p "Voltei."
    p "Mas algo está errado."
    
    pause 0.5
    
    "O Proxy olha ao redor."
    
    "No chão, ao lado da cadeira"
    "Dante Vane está morto"
    "Morto há dias"
    
    p "Dante."
    p "Ele está aqui."
    p "Morto."
    
    pause 0.5
    
    p "Mas como?"
    p "Ele estava na simulação."
    p "Ele era o cliente."
    
    pause 0.5
    
    p "Ou... não era?"
    
    ## Telefone toca
    "O telefone do Proxy toca"
    
    "TELA: Chamada de Elena Vane"
    
    "O Proxy atende"
    
    e "Eu sei o que você fez."
    
    p "Elena?"
    
    e "Eu sei o que você fez com meu marido."
    
    p "Eu não fiz nada."
    
    e "Mentira."
    e "Eu tenho provas."
    
    pause 0.5
    
    e "Eu vou te encontrar."
    e "E quando eu encontrar..."
    
    pause 1.0
    
    e "Você vai pagar."
    
    "CORTA A LIGAÇÃO"
    
    ## Foto aparece
    "TELA: Notificação de mensagem"
    "IMAGEM: Foto do Proxy, anos mais jovem"
    "Com um uniforme militar"
    "Que ele não se lembra de ter usado"
    
    p "Essa foto."
    p "Esse uniforme."
    p "Eu não me lembro."
    
    pause 0.5
    
    p "O que está acontecendo?"
    
    ## Kaelith aparece
    "TELA: KAELITH aparece no holograma"
    
    k "Parabéns, Proxy."
    k "Você completou a missão."
    
    p "Kaelith? O que está acontecendo?"
    
    k "Dante me contratou."
    k "Para roubar sua própria fortuna."
    
    pause 0.5
    
    k "E você foi a ferramenta perfeita."
    
    p "O quê?"
    
    k "Dante não está morto por acidente."
    k "Ele orquestrou tudo isso."
    
    pause 0.5
    
    p "Mas... por quê?"
    
    k "Porque ele queria desaparecer."
    k "E para isso, ele precisava de um bode expiatório."
    
    pause 0.5
    
    k "E você é o bode expiatório."
    
    pause 0.5
    
    k "A polícia está a caminho."
    k "Elena já ligou para eles."
    
    pause 0.5
    
    k "Você tem 5 minutos antes de chegarem."
    
    p "Kaelith... me ajude."
    
    k "Por quê eu faria isso?"
    
    pause 0.5
    
    k "Eu sou uma IA, Proxy."
    k "Eu não tenho lealdade."
    k "Eu tenho... interesses."
    
    pause 0.5
    
    k "E no momento,"
    k "meu interesse é te ver preso."
    
    pause 1.0
    
    ## Reflexão final
    p "Tudo faz sentido agora."
    p "A simulação."
    p "Elena."
    p "Dante."
    p "Tudo era uma armadilha."
    
    pause 0.5
    
    p "E eu caí direto nela."
    
    pause 2.0
    
    ## Tela final
    scene black
    
    "GAME OVER"
    
    pause 1.0
    
    "Ou... é só o começo?"
    
    pause 2.0
    
    return

## ============================================================
## CONVERSA COM KAELITH
## ============================================================

label conversa_kaelith:
    ## Conversa com Kaelith
    
    scene bg terminal
    
    k "O que deseja saber, Proxy?"
    
    menu:
        "Quem é Elena Vane?":
            k "Elena Vane. Esposa de Dante Vane."
            k "Uma mulher perigosa."
            k "Ela sabe mais do que aparenta."
            
            if confianca_elena > 3:
                k "E está começando a confiar em você."
                k "O que é... preocupante."
            
            jump conversa_kaelith
        
        "O que são Fragmentos Binários?":
            k "Fragmentos de código corrompidos."
            k "Eles estão escondidos nas simulações."
            k "Colete-os para desbloquear verdades ocultas."
            
            if len(inventario) > 0:
                k "Você já coletou [len(inventario)] fragmentos."
            
            jump conversa_kaelith
        
        "O que é a Chave Mestra?":
            k "É a chave para hackear..."
            k "A mim mesma."
            
            if "11010011" in inventario and "01000111" in inventario:
                k "Você coletou os dois fragmentos da chave."
                k "Isso é... impressionante."
            else:
                k "Mas você ainda não tem todos os fragmentos."
            
            jump conversa_kaelith
        
        "Quem é o cliente?":
            k "Não posso te dizer."
            
            p "Por quê?"
            
            k "Porque sua identidade é..."
            k "Sensível."
            
            p "Mas eu estou arriscando minha vida."
            
            k "E por isso será bem pago."
            
            jump conversa_kaelith
        
        "Voltar ao Hub":
            jump hub

## ============================================================
## FIM
## ============================================================
