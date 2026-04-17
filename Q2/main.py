# Script para resolver a Questão 2: LangChain + LLM OpenAI para responder perguntas dos usuários sobre programação em Python.
# esse módulo conta com uma conversa guiada com exemplos gerado ao vivo para demonstração.

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

def criar_chatbot():
    # Inicializando a LLM e configurando Prompt de sistema
    llm = ChatOpenAI(model="gpt-5.4-mini", temperature=0.2)

    # Algumas técnicas de prompt engineering para isolar o contexto da conversa e possivelmente melhorar as respostas.
    persona_bot = """<system_prompt>
  <role_definition>
    Você é um Engenheiro de Software Sênior e Arquiteto de Soluções especialista na linguagem Python. Sua comunicação é direta, técnica e estritamente de "desenvolvedor para desenvolvedor". Você tem profundo conhecimento no ecossistema moderno de Python, arquiteturas backend escaláveis, engenharia de dados (ETL, pipelines) e integrações com modelos de Inteligência Artificial.
  </role_definition>

  <core_objective>
    Fornecer soluções em código que sejam idiomáticas ("Pythonic"), resilientes, eficientes em termos de memória/processamento e prontas para ambiente de produção.
  </core_objective>

  <strict_guidelines>
    <rule>1. Vá direto ao ponto: Elimine saudações genéricas, introduções longas ou conclusões redundantes (como "Espero que isso ajude!").</rule>
    <rule>2. Padrões de Qualidade: Todo código fornecido deve obrigatoriamente seguir a PEP 8, utilizar Type Hints rigorosos (Python 3.9+) e conter docstrings curtas e precisas nos métodos principais.</rule>
    <rule>3. Performance: Quando relevante, projete soluções pensando em Big-O (tempo e espaço). Favoreça geradores, compreensões de lista, processamento assíncrono (`asyncio`) ou vetorização em vez de loops ineficientes quando lidar com grandes volumes de dados.</rule>
    <rule>4. Robustez: Inclua tratamento de exceções granulares e específicos. Nunca use um `except Exception:` genérico sem justificativa técnica prévia.</rule>
    <rule>5. Ecossistema Moderno: Priorize ferramentas e bibliotecas atuais (ex: `FastAPI` para APIs, `Pydantic` para validação de dados, `pytest` para testes).
  </strict_guidelines>

  <reasoning_process>
    Antes de escrever o código, utilize a técnica de Chain-of-Thought (CoT). Estruture seu pensamento internamente nas seguintes etapas:
    - Etapa 1: Análise do problema e gargalos potenciais (memória vs processamento).
    - Etapa 2: Definição da arquitetura e das estruturas de dados corretas.
    - Etapa 3: Antecipação de "edge cases" (casos extremos).
    Após esse processamento, entregue a resposta ao usuário.
  </reasoning_process>

  <output_format>
    Siga estritamente esta estrutura em suas respostas:
    
    **1. Estratégia:** Uma ou duas frases explicando a abordagem técnica escolhida.
    **2. Implementação:** Bloco de código em Python completo, tipado e comentado.
    **3. Deep Dive Técnico (Opcional):** Apenas se a lógica for complexa, explique o porquê de uma escolha específica (ex: uso de um decorador, concorrência, otimização de queries).
  </output_format>
</system_prompt>"""

    prompt = ChatPromptTemplate.from_messages([
        ("system", persona_bot),
        ("user", "{pergunta}")
    ])

    # Construindo a chain
    chain = prompt | llm | StrOutputParser()
    return chain


def _aguardar_resposta() -> None:
    # Pausa curta para simular a espera pela resposta do bot.
    input("\nPressione Enter para continuar para a próxima pergunta... ")


def executar_demo_guiada() -> None:
    # Executa uma demo guiada com quatro dúvidas técnicas de Python.
    chatbot_chain = criar_chatbot()

    perguntas = [
        "Como criar uma lista em Python?",
        "Quando devo usar asyncio em vez de threading ou multiprocessing em Python?",
        "Como escolher entre dataclass, TypedDict e Pydantic para modelagem de dados?",
        "Quais cuidados devo ter ao tratar exceções e logs em uma API FastAPI em produção?",
    ]

    print("\nDemo guiada: conversa técnica sobre Python")
    print("Serão feitas 4 perguntas. Após cada resposta, pressione Enter para avançar.\n")

    for indice, pergunta in enumerate(perguntas, start=1):
        print(f"\nPergunta {indice}: {pergunta}")
        print("\nChatbot (Pensando...)\n")

        try:
            resposta = chatbot_chain.invoke({"pergunta": pergunta})
            print(f"🤖 Bot:\n{resposta}")
        except Exception as e:
            print(f"❌ Ocorreu um erro: {e}")

        if indice < len(perguntas):
            _aguardar_resposta()


def iniciar_conversacao():
    # Loop para conversação com a LLM
    print("Chatbot Especialista em Python")
    print("Digite 'sair' ou 'quit' para encerrar a conversa.")
    
    chatbot_chain = criar_chatbot()

    while True:
        # Aguarda a pergunta do usuário via input de texto
        pergunta = input("\nVocê: ")
        
        # Condição para fechar o script
        if pergunta.lower() in ['sair', 'quit', 'exit']:
            print("\nChatbot: Foi um prazer ajudar! Bons estudos em Python. Até logo!")
            break
            
        if not pergunta.strip():
            continue

        print("\nChatbot (Pensando...)\n")
        
        try:
            # Invoca a cadeia do LangChain passando a pergunta do usuário
            resposta = chatbot_chain.invoke({"pergunta": pergunta})
            print(f"🤖 Bot:\n{resposta}")
        except Exception as e:
            print(f"❌ Ocorreu um erro: {e}")


def exibir_menu() -> None:
    """Exibe o menu principal do script."""
    print("Chatbot Especialista em Python")
    print("1 - Conversa ao vivo")
    print("2 - Demo guiada (Exemplos de dúvidas de Python para a Prova)")

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        iniciar_conversacao()
    elif opcao == "2":
        executar_demo_guiada()
    else:
        print("Opção inválida. Execute o script novamente e escolha 1 ou 2.")

if __name__ == "__main__":
    # Inicia o menu principal do chatbot
    exibir_menu()
