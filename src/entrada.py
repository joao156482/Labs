n = 14
min = 3
max = 28

def pedir_inteiro(mensagem, min=None, max=None):
    while True:
        texto = input(mensagem).strip()
        try:
            valor = int(texto)
        except ValueError:
            print("Entrada inválida: introduza um número inteiro.")
            continue
        if (min is not None and valor < min) or (max is not None and valor > max):
            print("Valor fora do intervalo permitido.")
            continue
        return valor

def ler_vetor():
    print(f"Introduza {n} valores entre {min} e {max}.")
    valores = []
    for i in range(n):
        valor = pedir_inteiro(f"Valor {i + 1}/{n}: ", min, max)
        valores.append(valor)
    return valores
