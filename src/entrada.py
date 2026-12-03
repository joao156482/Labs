## @file entrada.py
#  @brief Funções de leitura e validação de dados.
#  @details Valida os números inteiros introduzidos pelo
#  utilizador e garante o cumprimento dos limites definidos.


## @brief Número de elementos do vetor.
n = 14

## @brief Valor mínimo permitido.
min = 3

## @brief Valor máximo permitido.
max = 28


## @brief Solicita e valida um número inteiro.
#  @param mensagem Mensagem apresentada ao utilizador.
#  @param min Limite mínimo permitido (opcional).
#  @param max Limite máximo permitido (opcional).
#  @return Número inteiro validado.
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


## @brief Lê um vetor de números inteiros.
#  @details Solicita n valores dentro do intervalo permitido
#  e valida cada elemento antes de o adicionar ao vetor.
#  @return Lista de números inteiros validados.
def ler_vetor():
    print(f"Introduza {n} valores entre {min} e {max}.")
    valores = []
    for i in range(n):
        valor = pedir_inteiro(f"Valor {i + 1}/{n}: ", min, max)
        valores.append(valor)
    return valores

