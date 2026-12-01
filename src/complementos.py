l = 20
def linhas():
    print("="* l)

def titulo(texto):
    linhas()
    print(texto.center(l))
    linhas()

def pausa():
    input("\nAperta Enter para voltar ao menu")


def confirmar(pergunta):
    while True:
        resposta = input(f"{pergunta} (s/n): ").strip().lower()
        if resposta == "s":
            return True
        if resposta == "n":
            return False
        print("Responda com 's' ou 'n'.")

def mostrar_vetor(vetor, nome="Vetor"):
    texto = ""
    for x in vetor:
        texto += f"{x:4d}"
    print(f"{nome}:{texto}")