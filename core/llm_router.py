import ollama

def escolher_ferramenta(prompt_usuario):
    """Usa o LLM para decidir qual ferramenta usar, de forma simplificada."""
    # Este prompt é ainda mais direto para evitar que o modelo se confunda.
    prompt_sistema = f"""
Sua tarefa é classificar o prompt do usuário em uma ferramenta.
Responda APENAS com 'ferramenta|argumento'. Não escreva mais nada.

FERRAMENTAS:
- lembrar_info: O usuário está me dando uma informação para memorizar (ex: "meu nome é..."). O argumento deve ser 'chave|valor'.
- pesquisar_web: O usuário está pedindo uma informação do mundo real (notícias, fatos).
- verificar_hardware: O usuário está perguntando sobre o status do computador (CPU, RAM).
- executar_comando: O usuário pediu explicitamente para 'executar' um comando.
- conversar: Para todo o resto (saudações, perguntas sobre a memória, etc.).

EXEMPLOS:
- "Meu nome é Bruno" -> lembrar_info|user_name|Bruno
- "Qual a previsão do tempo?" -> pesquisar_web|previsão do tempo
- "Como está o uso da CPU?" -> verificar_hardware|cpu
- "Olá" -> conversar|Olá
- "Qual o meu nome?" -> conversar|Qual o meu nome?

PROMPT DO USUÁRIO:
'{prompt_usuario}'
"""
    
    response = ollama.generate(
        model='phi3',
        prompt=prompt_sistema,
        stream=False,
        options={"temperature": 0.0, "num_predict": 50} # Limita o tamanho da resposta
    )
    
    resposta_limpa = response['response'].strip().replace("'", "")
    
    partes = resposta_limpa.split('|')
    ferramenta = partes[0]
    
    if ferramenta == "lembrar_info":
        if len(partes) == 3:
            argumento = f"{partes[1]}|{partes[2]}"
            return ferramenta, argumento
    elif ferramenta in ["pesquisar_web", "verificar_hardware", "executar_comando", "conversar"]:
        if len(partes) >= 2:
            argumento = "|".join(partes[1:])
            return ferramenta, argumento

    # Se a resposta do LLM for mal formatada, assume que é uma conversa.
    return "conversar", prompt_usuario

