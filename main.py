## @file main.py
#  @brief Ficheiro principal da aplicação.
#  @details Controla a execução do programa, a apresentação
#  do menu e a comunicação entre os diferentes módulos.

from src.vetor import ordenar_metade, leitor_de_um_segundo_vetor, calculo_soma_media_d, mais_proximo, media_acima_da_media, quatro_vetor
from src.complementos import titulo, mostrar_vetor, pausa, confirmar, linhas
from src.entrada import pedir_inteiro, ler_vetor


## @brief Apresenta o menu principal da aplicação.
#  @details Mostra as seis operações disponíveis
#  e a opção para terminar o programa.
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


## @brief Executa o programa principal.
#  @details Lê o vetor inicial, apresenta o menu,
#  valida a opção selecionada e executa a operação
#  correspondente até o utilizador confirmar a saída.
def main():

    # Leitura do vetor inicial.
    vetor1 = ler_vetor()

    while True:
        mostrar_menu()
        opcao = pedir_inteiro("Opção: ", 0, 6)

        # Opção 0: Terminar o programa.
        if opcao == 0:
            if confirmar("Tem a certeza que quer sair?"):
                print("Programa terminado.")
                break
            continue

        # Opção 1: Quadrado dos elementos nos índices pares.
        elif opcao == 1:
            mostrar_vetor(vetor1, "Original")
            mostrar_vetor(quatro_vetor(vetor1), "Resultado")

        # Opção 2: Percentagem de valores acima da média.
        elif opcao == 2:
            percentagem, m, acima = media_acima_da_media(vetor1)
            print(f"Média: {m:.2f} | Acima da média: {percentagem:.2f}%")
            mostrar_vetor(acima, "Valores acima da média")

        # Opção 3: Determinação dos valores mais próximos.
        elif opcao == 3:
            alvo = pedir_inteiro("Introduza o valor-alvo: ")
            print(f"Valor(es) mais próximo(s) de {alvo}:")
            mostrar_vetor(mais_proximo(vetor1, alvo), "Resultado")

        # Opção 4: Ordenação das duas metades do vetor.
        elif opcao == 4:
            mostrar_vetor(vetor1, "Original")
            mostrar_vetor(ordenar_metade(vetor1), "Resultado")

        # Opção 5: Soma e média dos elementos divisíveis.
        elif opcao == 5:
            d = 0

            # Garante que o divisor é diferente de zero.
            while d == 0:
                d = pedir_inteiro("Introduza d: ")
                if d == 0:
                    print("d não pode ser 0.")

            resultado = calculo_soma_media_d(vetor1, d)

            # Trata a ausência de elementos divisíveis.
            if resultado is None:
                print(f"Nenhum valor é divisível por {d}.")
            else:
                soma, media_d = resultado
                print(f"Soma: {soma} | Média: {media_d:.2f}")

        # Opção 6: Multiplicação de uma matriz por um inteiro.
        elif opcao == 6:
            vetor2 = ler_vetor()
            k = pedir_inteiro("Introduza o inteiro para multiplicar: ")
            print(f"Multiplicada por {k}:")
            leitor_de_um_segundo_vetor(vetor1, vetor2, k)

        # Aguarda antes de voltar ao menu principal.
        pausa()


# Executa o programa quando o ficheiro é iniciado diretamente.
if __name__ == "__main__":
    main()
