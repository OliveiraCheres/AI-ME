from core.llm_router import escolher_ferramenta
from core.conversation import (
    conversar, historico_conversa, NOME_ASSISTENTE_ATIVO, 
    carregar_personalidade, LISTA_PERSONALIDADES
)
from core.memory import salvar_memoria_item, MEMORIA_ATUAL
from skills.system import verificar_hardware, executar_comando
from skills.web import pesquisar_web

def main():
    """Loop principal do assistente."""
    print(f"Olá! Eu sou '{NOME_ASSISTENTE_ATIVO}'. Como posso te ajudar?")
    
    while True:
        try:
            prompt_usuario = input(f"\nVocê ({MEMORIA_ATUAL.get('user_name', 'usuário')}): ")
            prompt_lower = prompt_usuario.lower()
            
            comando_personalidade_encontrado = False

            # Lógica de comando fixo para mudar de personalidade
            comandos_gatilho = ['mudar_personalidade', 'usar_personalidade']
            for gatilho in comandos_gatilho:
                if prompt_lower.startswith(gatilho):
                    partes = prompt_usuario.split()
                    if len(partes) > 1:
                        nome_persona = partes[1].strip()
                        if nome_persona in LISTA_PERSONALIDADES:
                            resposta = carregar_personalidade(nome_persona)
                            print(f"🤖 {NOME_ASSISTENTE_ATIVO}: {resposta}")
                            comando_personalidade_encontrado = True
                            break
                        else:
                            print(f"🤖 {NOME_ASSISTENTE_ATIVO}: Personalidade '{nome_persona}' não encontrada.")
                            comando_personalidade_encontrado = True
                            break
            
            if comando_personalidade_encontrado:
                continue

            # Se não for um comando de personalidade, continua para o LLM
            ferramenta, argumento = escolher_ferramenta(prompt_usuario)
            print(f"🧠 Ferramenta escolhida: {ferramenta}")

            if ferramenta == "lembrar_info":
                partes_memoria = argumento.split('|', 1)
                if len(partes_memoria) == 2:
                    chave, valor = partes_memoria
                    salvar_memoria_item(chave.strip(), valor.strip())
                    print(f"🧠 Memória atualizada: '{chave.strip()}' foi definido como '{valor.strip()}'")
                    # Confirmação para o usuário
                    resposta_confirmacao = f"Entendido. Vou me lembrar que {chave.replace('_', ' ')} é {valor}."
                    print(f"🤖 {NOME_ASSISTENTE_ATIVO}: {resposta_confirmacao}")
                    historico_conversa.append({'role': 'assistant', 'content': resposta_confirmacao})
                else:
                    print("⚠️ Erro no formato do argumento de lembrar_info.")

            elif ferramenta == "pesquisar_web":
                # Lógica simplificada: a função de pesquisa agora é inteligente
                resposta = pesquisar_web(argumento)
                print(f"🤖 {NOME_ASSISTENTE_ATIVO}: {resposta}")
                historico_conversa.append({'role': 'assistant', 'content': resposta})

            elif ferramenta == "verificar_hardware":
                resposta = verificar_hardware(argumento)
                print(f"🤖 {NOME_ASSISTENTE_ATIVO}: {resposta}")
                historico_conversa.append({'role': 'assistant', 'content': resposta})
                
            elif ferramenta == "executar_comando":
                resposta = executar_comando(argumento)
                print(f"🤖 {NOME_ASSISTENTE_ATIVO}: A execução do comando retornou:\n{resposta}")
                historico_conversa.append({'role': 'assistant', 'content': f"Executei o comando '{argumento}'."})
                
            elif ferramenta == "conversar":
                conversar(argumento)

        except KeyboardInterrupt:
            print(f"\n🤖 {NOME_ASSISTENTE_ATIVO}: Interrupção recebida. Desativando.")
            break
        except Exception as e:
            print(f"\n🤖 {NOME_ASSISTENTE_ATIVO}: Ocorreu um erro inesperado em meu sistema: {e}")

if __name__ == "__main__":
    main()

