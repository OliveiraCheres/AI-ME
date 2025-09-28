import ollama
from ddgs import DDGS

def pesquisar_web(query):
    """
    Pesquisa na web, resume os resultados e anexa as fontes consultadas.
    """
    print(f"🌐 Pesquisando por: {query}")
    try:
        # --- ESTRATÉGIA 1: Pesquisa de texto ---
        print("Buscando informações na web...")
        with DDGS() as ddgs:
            resultados_texto = list(ddgs.text(query, max_results=3))

        if not resultados_texto:
            print("❌ A pesquisa não retornou nenhum resultado.")
            return "Desculpe, não consegui encontrar nenhuma informação sobre isso."

        # --- ESTRATÉGIA 2: Usar o LLM para resumir e coletar fontes ---
        contexto = ""
        fontes = [] # Lista para armazenar as fontes formatadas
        for res in resultados_texto:
            contexto += f"Fonte: {res['title']}\nConteúdo: {res['body']}\n\n"
            # Adiciona o título e o link à lista de fontes
            fontes.append(f"- {res['title']}: {res['href']}")
        
        prompt_resumo = f"""
Com base no seguinte contexto de pesquisa, responda de forma concisa à pergunta original do usuário.
Responda diretamente e em português. Não adicione nenhuma informação que não esteja no contexto.

Pergunta Original: "{query}"

Contexto da Pesprequisa:
{contexto}
"""
        # Chamada de LLM isolada para resumir o contexto
        response = ollama.generate(
            model='phi3',
            prompt=prompt_resumo,
            stream=False
        )
        print("✅ Resumo da pesquisa gerado.")
        
        resumo = response['response'].strip()
        
        # Constrói a seção de fontes para adicionar à resposta
        if fontes:
            fontes_texto = "\n\nFontes consultadas:\n" + "\n".join(fontes)
            resposta_final = resumo + fontes_texto
        else:
            resposta_final = resumo

        return resposta_final

    except Exception as e:
        print(f"❌ Erro crítico na pesquisa: {e}")
        return "Desculpe, ocorreu um erro durante a pesquisa na web."

