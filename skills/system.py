# skills/system.py
import subprocess
import psutil
import os
from core.conversation import carregar_personalidade, LISTA_PERSONALIDADES # <-- Importa a lista

def mudar_personalidade(nome_personalidade):
    """Carrega a personalidade escolhida ou lista as opções disponíveis."""
    if not nome_personalidade or nome_personalidade.strip() == '':
        # Usa a lista dinâmica para mostrar as opções
        return f"Por favor, especifique uma personalidade. As opções são: {', '.join(LISTA_PERSONALIDADES)}."

    # Chama a função do módulo de conversação para fazer a alteração
    return carregar_personalidade(nome_personalidade)

# ... (As funções executar_comando e verificar_hardware continuam iguais)
def executar_comando(comando):
    """Executa um comando no terminal e retorna a saída."""
    try:
        print(f"⚙️  Executando comando: {comando}")
        resultado = subprocess.run(
            comando, shell=True, capture_output=True, text=True, check=True, timeout=15
        )
        return resultado.stdout
    except subprocess.CalledProcessError as e:
        return f"Erro ao executar o comando: {e.stderr}"
    except subprocess.TimeoutExpired:
        return "Erro: O comando demorou demais para responder."

def verificar_hardware(info_solicitada):
    """Verifica o status do hardware (CPU ou RAM)."""
    if info_solicitada == "cpu":
        uso_cpu = psutil.cpu_percent(interval=1)
        return f"Eu estou utilizando {uso_cpu}% do meu processador (CPU) neste momento."
    elif info_solicitada == "ram":
        memoria = psutil.virtual_memory()
        uso_ram_gb = memoria.used / (1024**3)
        total_ram_gb = memoria.total / (1024**3)
        percentual_ram = memoria.percent
        return (f"Minha memória RAM está com {percentual_ram}% de uso. ({uso_ram_gb:.2f}GB de {total_ram_gb:.2f}GB)")
    return "Não consigo verificar essa informação de hardware."

