def quatro_vetor(vetor):
    resultado = []
    for valor in range(len(vetor)):
        if valor % 2 ==0:
            resultado.append(vetor[valor] * vetor[valor])
        else:
            resultado.append(vetor[valor])
    return resultado


def media(vetor):
    media = sum(vetor)/len(vetor)
    return media


def media_acima_da_media(vetor):
    m = media(vetor)
    acima = []
    for x in vetor:
        if x > m:
            acima.append(x)
    percentagem = 100 * len(acima) / len(vetor)
    return percentagem, m, acima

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


def calculo_soma_media_d(vetor, d):
    divisivel = []
    for num in vetor:
        if num % d == 0:
            divisivel.append(num)
    if len(divisivel) == 0:
        print(f"Nenhum número é dívisivel por {d}")
    
    soma = sum(divisivel)
    media = sum(divisivel)/len(divisivel)
    return soma, media


def leitor_de_um_segundo_vetor(vetor1, vetor2, k):
    matriz = [vetor1, vetor2]
    for linha in matriz:
        for x in linha:
            print(f"{x * k:4d}", end="")
        print()


