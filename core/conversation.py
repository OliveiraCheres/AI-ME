import ollama
import os
from core.memory import MEMORIA_ATUAL, carregar_memoria

PERSONALITIES_DIR = "personalities"
DEFAULT_PERSONALITY = "default.txt"

NOME_ASSISTENTE_ATIVO = "Core" # <--- CORREÇÃO AQUI
PROMPT_TEMPLATE = "" # Armazena o template da personalidade
PERSONALIDADE_ATIVA = "default" # Armazena o nome da personalidade ativa
historico_conversa = []
LISTA_PERSONALIDADES = []

def inicializar_personalidades():
    """Escaneia a pasta de personalidades e carrega a padrão."""
    global LISTA_PERSONALIDADES
    try:
        if not os.path.isdir(PERSONALITIES_DIR):
            os.makedirs(PERSONALITIES_DIR)
        
        LISTA_PERSONALIDADES = [
            os.path.splitext(f)[0] for f in os.listdir(PERSONALITIES_DIR) if f.endswith('.txt')
        ]
        print(f"🔎 Personalidades encontradas: {LISTA_PERSONALIDADES}")

        if 'default' in LISTA_PERSONALIDADES:
             carregar_personalidade('default')
        elif LISTA_PERSONALIDADES:
             carregar_personalidade(LISTA_PERSONALIDADES[0])
        else:
            print("⚠️ Nenhuma personalidade encontrada. Usando fallback.")
            historico_conversa.append({'role': 'system', 'content': 'Você é um assistente prestativo.'})
    except Exception as e:
        print(f"❌ Erro ao inicializar personalidades: {e}")

def carregar_personalidade(nome_arquivo=None):
    """Lê um arquivo de personalidade, armazena o template e atualiza o prompt de sistema."""
    global historico_conversa, NOME_ASSISTENTE_ATIVO, PROMPT_TEMPLATE, PERSONALIDADE_ATIVA
    
    if nome_arquivo is None:
        nome_arquivo = PERSONALIDADE_ATIVA
    
    try:
        caminho_arquivo = os.path.join(PERSONALITIES_DIR, nome_arquivo + '.txt')
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            linhas = f.readlines()
        
        nome_lido = NOME_ASSISTENTE_ATIVO
        prompt_bruto = ""
        if linhas and linhas[0].lower().startswith('name:'):
            nome_lido = linhas[0].replace('name:', '').strip()
            prompt_bruto = "".join(linhas[1:]).strip()
        else:
            prompt_bruto = "".join(linhas).strip()

        NOME_ASSISTENTE_ATIVO = nome_lido
        PROMPT_TEMPLATE = prompt_bruto
        PERSONALIDADE_ATIVA = nome_arquivo

        atualizar_prompt_com_memoria()
        
        return f"Personalidade alterada para '{nome_arquivo}'. Agora estou operando como {NOME_ASSISTENTE_ATIVO}."
    except FileNotFoundError:
        return f"Erro: Não foi possível encontrar a personalidade '{nome_arquivo}'. Opções: {', '.join(LISTA_PERSONALIDADES)}"
    except Exception as e:
        return f"Ocorreu um erro ao carregar a personalidade: {e}"

def atualizar_prompt_com_memoria():
    """Formata o template do prompt com a memória atual e atualiza o histórico."""
    global historico_conversa
    carregar_memoria()
    prompt_sistema_formatado = PROMPT_TEMPLATE.format(**MEMORIA_ATUAL)
    
    if not historico_conversa or historico_conversa[0]['role'] != 'system':
        historico_conversa.insert(0, {'role': 'system', 'content': prompt_sistema_formatado})
    else:
        historico_conversa[0]['content'] = prompt_sistema_formatado

def conversar(prompt):
    """Envia o prompt para o LLM local, garantindo que o contexto da memória está atualizado."""
    global historico_conversa
    
    atualizar_prompt_com_memoria()
    
    historico_conversa.append({'role': 'user', 'content': prompt})
    
    # A CORREÇÃO ESTÁ AQUI: Adicionando 'options' para limitar a resposta e evitar loops.
    stream = ollama.chat(
        model='phi3', 
        messages=historico_conversa, 
        stream=True,
        options={"num_predict": 150, "temperature": 0.7}
    )
    
    resposta_completa = ""
    print(f"🤖 {NOME_ASSISTENTE_ATIVO}:", end="", flush=True)
    for chunk in stream:
        parte_resposta = chunk['message']['content']
        print(parte_resposta, end="", flush=True)
        resposta_completa += parte_resposta
    
    print()
    historico_conversa.append({'role': 'assistant', 'content': resposta_completa})
    return None

inicializar_personalidades()

