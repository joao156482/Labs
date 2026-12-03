## @file vetor.py
#  @brief Operações matemáticas sobre vetores e matrizes.
#  @details Implementa as operações de cálculo, ordenação
#  e manipulação de vetores e matrizes.


## @brief Calcula o quadrado dos elementos nos índices pares.
#  @param vetor Lista de números inteiros.
#  @return Vetor com os elementos dos índices pares elevados ao quadrado.
def quatro_vetor(vetor):
    resultado = []
    for valor in range(len(vetor)):
        if valor % 2 == 0:
            resultado.append(vetor[valor] * vetor[valor])
        else:
            resultado.append(vetor[valor])
    return resultado


## @brief Calcula a média aritmética dos elementos.
#  @param vetor Lista não vazia de números inteiros.
#  @return Média aritmética do vetor.
def media(vetor):
    media = sum(vetor)/len(vetor)
    return media


## @brief Calcula a percentagem de valores acima da média.
#  @param vetor Lista não vazia de números inteiros.
#  @return Tuplo com a percentagem, a média e os valores acima da média.
def media_acima_da_media(vetor):
    m = media(vetor)
    acima = []
    for x in vetor:
        if x > m:
            acima.append(x)
    percentagem = 100 * len(acima) / len(vetor)
    return percentagem, m, acima


## @brief Determina os valores mais próximos de um alvo.
#  @param vetor Lista não vazia de números inteiros.
#  @param alvo Valor inteiro de referência.
#  @return Lista de valores distintos mais próximos do alvo.
def mais_proximo(vetor, alvo):
    menor = abs(vetor[0] - alvo)
    for num in vetor:
        distancia = abs(num - alvo)
        if distancia < menor:
            menor = distancia

    resultado = []
    for num in vetor:
        if abs(num - alvo) == menor:
            if num not in resultado:
                resultado.append(num)
    return resultado


## @brief Ordena as duas metades de um vetor.
#  @details Ordena a primeira metade por ordem crescente
#  e a segunda por ordem decrescente. Se o tamanho for
#  ímpar, mantém o elemento central.
#  @param vetor Lista de números inteiros.
#  @return Vetor com as duas metades ordenadas.
def ordenar_metade(vetor):
    n = len(vetor)
    meio = n // 2
    primeira_metade = sorted(vetor[:meio])
    if n % 2 == 1:
        centro = [vetor[meio]]
        segunda_metade = sorted(vetor[meio + 1:], reverse=True)
    else:
        centro = []
        segunda_metade = sorted(vetor[meio:], reverse=True)
    return primeira_metade + centro + segunda_metade


## @brief Calcula a soma e a média dos elementos divisíveis por d.
#  @param vetor Lista de números inteiros.
#  @param d Divisor inteiro diferente de zero.
#  @return Tuplo com a soma e a média, ou None se não existirem
#  elementos divisíveis.
def calculo_soma_media_d(vetor, d):
    divisivel = []
    for num in vetor:
        if num % d == 0:
            divisivel.append(num)

    # Evita a divisão por zero quando não existem valores divisíveis.
    if len(divisivel) == 0:
        return None

    soma = sum(divisivel)
    media = sum(divisivel)/len(divisivel)
    return soma, media


## @brief Multiplica uma matriz de duas linhas por um inteiro.
#  @param vetor1 Primeiro vetor da matriz.
#  @param vetor2 Segundo vetor da matriz.
#  @param k Fator inteiro de multiplicação.
#  @details Apresenta diretamente os elementos da matriz resultante.
def leitor_de_um_segundo_vetor(vetor1, vetor2, k):
    matriz = [vetor1, vetor2]
    for linha in matriz:
        for x in linha:
            print(f"{x * k:4d}", end="")
        print()



