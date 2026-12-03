@page utilizacao Guia de Utilização

## Introdução

Este guia descreve o funcionamento da aplicação desenvolvida
pelo Grupo 4 no âmbito da unidade curricular de Laboratórios
de Informática.

## Iniciar o Programa

Na pasta principal do projeto, executar:

    python main.py

## Introdução dos Dados

O utilizador deve introduzir 14 números inteiros compreendidos
entre 3 e 28, inclusive.

Caso seja introduzido um valor inválido, o programa apresenta
uma mensagem de erro e solicita novamente o valor.

## Menu Principal

| Opção | Operação |
|---|---|
| 1 | Quadrado dos elementos nos índices pares |
| 2 | Percentagem de valores acima da média |
| 3 | Valores mais próximos de um alvo |
| 4 | Ordenação das duas metades |
| 5 | Soma e média dos valores divisíveis por d |
| 6 | Multiplicação de uma matriz por um inteiro |
| 0 | Terminar o programa |

## Descrição das Operações

### Operação 1 - Quadrado dos Elementos

Calcula o quadrado dos elementos nos índices pares,
mantendo os restantes elementos inalterados.

A numeração dos índices começa em zero, seguindo
a convenção utilizada pela linguagem Python.

Exemplo simplificado:

    Vetor original:  4  5  6  7
    Resultado:      16  5  36  7

### Operação 2 - Percentagem Acima da Média

Calcula a média aritmética do vetor e determina
a percentagem de elementos estritamente superiores à média.

Exemplo simplificado:

    Vetor: 4  5  6  7
    Média: 5.50
    Percentagem: 50.00%
    Valores acima da média: 6  7

### Operação 3 - Valores Mais Próximos

Solicita um valor-alvo e determina os elementos
com a menor distância absoluta relativamente ao alvo.

Em caso de empate, são apresentados todos os valores
distintos que possuem a mesma distância mínima.

Exemplo simplificado:

    Vetor: 5  7  9
    Alvo: 6
    Resultado: 5  7

### Operação 4 - Ordenação das Metades

Ordena a primeira metade do vetor por ordem crescente
e a segunda metade por ordem decrescente.

Se o vetor tiver uma dimensão ímpar, o elemento central
permanece na sua posição original.

Exemplo simplificado:

    Vetor original: 8  3  5  10  6  12  9
    Resultado:      3  5  8  10  12  9  6

### Operação 5 - Soma e Média dos Divisíveis

Solicita um divisor inteiro diferente de zero e calcula
a soma e a média dos elementos divisíveis por esse valor.

Exemplo simplificado:

    Vetor: 4  5  6  8
    Divisor: 2
    Soma: 18
    Média: 6.00

Se não existirem elementos divisíveis, o programa apresenta
uma mensagem informativa e permite continuar a execução.

### Operação 6 - Multiplicação de uma Matriz

Solicita um segundo vetor e constrói uma matriz com duas linhas.

A primeira linha corresponde ao vetor inicial e a segunda
ao novo vetor. Todos os elementos são multiplicados pelo
inteiro introduzido pelo utilizador.

Exemplo simplificado:

    Vetor inicial: 3  7  2  5
    Segundo vetor: 4  1  6  2
    Multiplicador: 2

    Resultado:
    6  14   4  10
    8   2  12   4

### Opção 0 - Terminar o Programa

O programa solicita uma confirmação antes de terminar.

- Resposta s: termina a execução.
- Resposta n: regressa ao menu principal.

## Observações

Os exemplos apresentados neste guia utilizam vetores
reduzidos para facilitar a compreensão das operações.

Na execução normal da aplicação, os vetores possuem
14 elementos com valores compreendidos entre 3 e 28.

## Testes e Validação

Os procedimentos e resultados dos testes encontram-se
descritos na página @ref testes.
