import json
import os

MEMORY_FILE = "memory.json"
MEMORIA_ATUAL = {}

def carregar_memoria():
    """Carrega os dados do arquivo JSON para a memória do programa."""
    global MEMORIA_ATUAL
    try:
        if os.path.exists(MEMORY_FILE):
            with open(MEMORY_FILE, 'r', encoding='utf-8') as f:
                MEMORIA_ATUAL = json.load(f)
        else:
            # Cria um arquivo de memória padrão se ele não existir
            MEMORIA_ATUAL = {"user_name": "usuário"}
            salvar_memoria_completa()
    except (json.JSONDecodeError, FileNotFoundError):
        print("⚠️  Aviso: Não foi possível carregar o arquivo de memória ou ele está corrompido. Usando memória padrão.")
        MEMORIA_ATUAL = {"user_name": "usuário"}

def salvar_memoria_completa():
    """Salva todo o objeto de memória no arquivo JSON."""
    with open(MEMORY_FILE, 'w', encoding='utf-8') as f:
        json.dump(MEMORIA_ATUAL, f, indent=4, ensure_ascii=False)

def salvar_memoria_item(chave, valor):
    """Atualiza um item específico na memória e salva no arquivo."""
    global MEMORIA_ATUAL
    MEMORIA_ATUAL[chave] = valor
    salvar_memoria_completa()
    print(f"🧠 Memória atualizada: '{chave}' foi definido como '{valor}'")

# Carrega a memória quando o programa inicia
carregar_memoria()
