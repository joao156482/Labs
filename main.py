from src.vetor import ordenar_metade, leitor_de_um_segundo_vetor, calculo_soma_media_d, mais_proximo, media_acima_da_media, quatro_vetor
from src.complementos import titulo, mostrar_vetor, pausa, confirmar, linhas
from src.entrada import pedir_inteiro, ler_vetor

def mostrar_menu():
    print()
    titulo("MENU")
    print("1 - Quadrado dos elementos nas posições pares")
    print("2 - Percentagem de valores acima da média")
    print("3 - Valor(es) mais próximo(s) de um alvo")
    print("4 - Ordenar metades (crescente / decrescente)")
    print("5 - Soma e média dos divisíveis por d")
    print("6 - Matriz 2xN multiplicada por um inteiro")
    print("0 - Sair")

def main():
    vetor1 = ler_vetor()
    while True:
        mostrar_menu()
        opcao = pedir_inteiro("Opção: ", 0, 6)

        if opcao == 0:
            if confirmar("Tem a certeza que quer sair?"):
                print("Programa terminado.")
                break
            continue
        elif opcao == 1:
            mostrar_vetor(vetor1, "Original")
            mostrar_vetor(quatro_vetor(vetor1), "Resultado")

        elif opcao == 2:
            percentagem, m, acima = media_acima_da_media(vetor1)
            print(f"Média: {m:.2f} | Acima da média: {percentagem:.2f}%")
            mostrar_vetor(acima, "Valores acima da média")

        elif opcao == 3:
            alvo = pedir_inteiro("Introduza o valor-alvo: ")
            print(f"Valor(es) mais próximo(s) de {alvo}:")
            mostrar_vetor(mais_proximo(vetor1, alvo), "Resultado")

        elif opcao == 4:
            mostrar_vetor(vetor1, "Original")
            mostrar_vetor(ordenar_metade(vetor1), "Resultado")

        elif opcao == 5:
            d = 0
            while d == 0:
                d = pedir_inteiro("Introduza d: ")
                if d == 0:
                    print("d não pode ser 0.")
            resultado = calculo_soma_media_d(vetor1, d)
            if resultado is None:
                print(f"Nenhum valor é divisível por {d}.")
            else:
                soma, media_d = resultado
                print(f"Soma: {soma} | Média: {media_d:.2f}")

        elif opcao == 6:
            vetor2 = ler_vetor()
            k = pedir_inteiro("Introduza o inteiro para multiplicar: ")
            print(f"Multiplicada por {k}:")
            leitor_de_um_segundo_vetor(vetor1, vetor2, k)
        pausa()


if __name__ == "__main__":
    main()