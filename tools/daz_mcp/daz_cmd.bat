@echo off
REM Daz Studio MCP - Wrapper para envio de comandos
REM Uso: daz_cmd.bat [comando] [argumentos]

set COMMAND_FILE=%TEMP%\daz_mcp\command.txt
set LOG_FILE=%TEMP%\daz_mcp\log.txt

if not exist "%TEMP%\daz_mcp" mkdir "%TEMP%\daz_mcp"

if "%1"=="" (
    echo Uso: daz_cmd.bat [comando] [argumentos]
    echo.
    echo Comandos disponíveis:
    echo   create [nome]     - Cria um personagem
    echo   pose [nome]       - Aplica uma pose
    echo   camera [x y z]    - Configura câmera
    echo   light [tipo] [int] - Configura luz
    echo   render [caminho]  - Renderiza cena
    echo   export [caminho]  - Exporta cena
    echo   status            - Verifica status
    echo.
    goto :eof
)

REM Monta o comando
set CMD=%1
shift
:loop
if not "%1"=="" (
    set CMD=%CMD% %1
    shift
    goto loop
)

REM Envia o comando
echo %CMD% > "%COMMAND_FILE%"
echo Comando enviado: %CMD%

REM Espera um pouco e mostra o log
timeout /t 2 /nobreak >nul
if exist "%LOG_FILE%" (
    echo.
    echo Último log:
    type "%LOG_FILE%"
)
