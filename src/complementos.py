## @file complementos.py
#  @brief Funções auxiliares da interface do utilizador.
#  @details Permite apresentar títulos, vetores, separadores
#  e solicitar confirmações ao utilizador.


## @brief Largura das linhas de separação.
l = 20


## @brief Apresenta uma linha horizontal de separação.
def linhas():
    print("="* l)


## @brief Apresenta um título centrado entre duas linhas.
#  @param texto Texto do título a apresentar.
def titulo(texto):
    linhas()
    print(texto.center(l))
    linhas()


## @brief Aguarda que o utilizador pressione Enter.
def pausa():
    input("\nAperta Enter para voltar ao menu")


## @brief Solicita uma confirmação ao utilizador.
#  @details Repete a pergunta até receber uma resposta válida.
#  @param pergunta Pergunta apresentada ao utilizador.
#  @return True se a resposta for 's' ou False se for 'n'.
def confirmar(pergunta):
    while True:
        resposta = input(f"{pergunta} (s/n): ").strip().lower()
        if resposta == "s":
            return True
        if resposta == "n":
            return False
        print("Responda com 's' ou 'n'.")


## @brief Apresenta os elementos de um vetor.
#  @param vetor Lista de números inteiros a apresentar.
#  @param nome Nome utilizado para identificar o vetor.
def mostrar_vetor(vetor, nome="Vetor"):
    texto = ""
    for x in vetor:
        texto += f"{x:4d}"
    print(f"{nome}:{texto}")
