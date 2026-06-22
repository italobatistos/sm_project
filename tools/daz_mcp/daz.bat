@echo off
REM Daz Studio MCP - Envio rápido de comandos
REM Uso: daz.bat [comando] [argumentos]

set COMMAND_FILE=C:\simulacrum_protocol\tools\daz_mcp\command.txt
set RESULT_FILE=C:\simulacrum_protocol\tools\daz_mcp\result.txt

if "%1"=="" (
    echo Uso: daz.bat [comando] [argumentos]
    echo.
    echo Exemplos:
    echo   daz.bat status
    echo   daz.bat info
    echo   daz.bat camera 0 1.2 3
    echo   daz.bat light point 0.8
    echo   daz.bat render "C:\output\render.png" 1920 1080
    echo   daz.bat export "C:\output\scene.duf"
    echo   daz.bat list people
    echo   daz.bat clear
    echo   daz.bat help
    goto :eof
)

REM Remove resultado anterior
if exist "%RESULT_FILE%" del "%RESULT_FILE%"

REM Monta o comando
set CMD=%1
shift
:loop
if not "%~1"=="" (
    set CMD=%CMD% %~1
    shift
    goto loop
)

REM Envia o comando
echo %CMD% > "%COMMAND_FILE%"
echo Comando enviado: %CMD%

REM Aguarda resultado (máximo 10 segundos)
echo Aguardando resultado...
set /a count=0
:wait
if exist "%RESULT_FILE%" goto show
set /a count+=1
if %count% geq 100 goto timeout
timeout /t 0.1 /nobreak >nul
goto wait

:show
echo.
echo Resultado:
type "%RESULT_FILE%"
del "%RESULT_FILE%"
goto :eof

:timeout
echo.
echo Timeout: Nenhum resultado recebido
echo Verifique se o Daz Studio esta aberto com o script MCP rodando
