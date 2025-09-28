@echo off
REM Define o título da janela do console para algo mais amigável.
title Assistente Core

REM Navega para o diretório do projeto. O /d é importante caso o script esteja em um drive diferente.
cd /d "C:\Users\MASTER\Documents\3.Projeto_MI\machinespirit"

REM Verifica se o ambiente virtual existe antes de tentar ativá-lo.
echo Ativando o ambiente virtual...
IF NOT EXIST ".\venv\Scripts\activate.bat" (
    echo Erro: Ambiente virtual nao encontrado!
    pause
    exit
)

REM Ativa o ambiente virtual. 'call' é usado para que o script continue após a ativação.
call .\venv\Scripts\activate.bat

REM Executa o script principal do Python.
echo Iniciando o Core...
python main.py

REM O comando 'pause' mantém a janela aberta no final, para que você possa ver qualquer mensagem de saída.
echo.
echo O programa foi finalizado. Pressione qualquer tecla para fechar esta janela.
pause
