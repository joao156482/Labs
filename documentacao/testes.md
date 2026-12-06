@page testes Testes e Validação

## Introdução

Foram realizados testes manuais para verificar a correção,
a robustez e o comportamento da aplicação desenvolvida
pelo Grupo 4.

Os testes foram organizados em três categorias:

- Testes funcionais;
- Testes matemáticos adicionais;
- Testes de validação de entrada.

## Ambiente de Testes

- Sistema operativo: Windows
- Linguagem de programação: Python 3.13.14
- Ambiente de desenvolvimento: Visual Studio Code
- Data de realização: 3 de dezembro de 2026

## Metodologia

Os testes funcionais foram realizados através do menu
principal da aplicação.

Os testes matemáticos adicionais e os testes de validação
foram realizados diretamente no interpretador de Python,
através da importação das funções dos respetivos módulos.

Os resultados obtidos foram comparados com os resultados
esperados para cada caso de teste.

## Testes Funcionais

Para os testes funcionais, foi utilizado o seguinte vetor:

    [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17]

| ID | Operação | Resultado esperado | Resultado obtido | Estado |
|---|---|---|---|---|
| TF01 | Quadrado dos índices pares | Quadrado dos elementos nos índices 0, 2, 4, 6, 8, 10 e 12 | Conforme esperado | Aprovado |
| TF02 | Percentagem acima da média | Média 10.50 e percentagem 50.00% | Média 10.50 e percentagem 50.00% | Aprovado |
| TF03 | Valor mais próximo do alvo 2 | 4 | 4 | Aprovado |
| TF04 | Ordenação das metades | Primeira metade crescente e segunda decrescente | Conforme esperado | Aprovado |
| TF05 | Soma e média com divisor 2 | Soma 70 e média 10.00 | Soma 70 e média 10.00 | Aprovado |
| TF06 | Divisor 29 | Mensagem de ausência de valores divisíveis | Mensagem apresentada sem erro | Aprovado |
| TF07 | Divisor 0 | Rejeição e solicitação de novo divisor | Conforme esperado | Aprovado |
| TF08 | Multiplicação da matriz por 2 | Todos os elementos multiplicados por 2 | Conforme esperado | Aprovado |
| TF09 | Confirmação de saída | n regressa ao menu e s termina o programa | Conforme esperado | Aprovado |

## Testes Matemáticos Adicionais

Foram utilizados vetores de diferentes dimensões para
verificar a reutilização e a escalabilidade das funções.

| ID | Caso de teste | Resultado esperado | Resultado obtido | Estado |
|---|---|---|---|---|
| TM01 | Vetor [5, 7, 9] e alvo 6 | [5, 7] | [5, 7] | Aprovado |
| TM02 | Vetor [5, 5, 7] e alvo 6 | [5, 7] | [5, 7] | Aprovado |
| TM03 | Vetor [5, 5, 5] | 0% acima da média | 0% acima da média | Aprovado |
| TM04 | Ordenação do vetor [8, 3, 5, 10, 6, 12, 9] | [3, 5, 8, 10, 12, 9, 6] | Conforme esperado | Aprovado |
| TM05 | Vetor [4, 5, 6, 8] e divisor -2 | Soma 18 e média 6.00 | Soma 18 e média 6.00 | Aprovado |
| TM06 | Vetor [3, 5, 7] e divisor 2 | None | None | Aprovado |
| TM07 | Multiplicação de uma matriz por zero | Todos os elementos iguais a zero | Conforme esperado | Aprovado |
| TM08 | Exemplo de multiplicação apresentado no enunciado | Matriz com os valores esperados | Conforme esperado | Aprovado |

## Validação de Entrada

Os testes de validação verificaram a capacidade do programa
para rejeitar entradas inválidas e aceitar valores dentro
dos limites definidos.

| ID | Entrada | Resultado esperado | Resultado obtido | Estado |
|---|---|---|---|---|
| TV01 | abc | Rejeitar texto | Rejeitado | Aprovado |
| TV02 | 4.5 | Rejeitar números decimais | Rejeitado | Aprovado |
| TV03 | 2 | Rejeitar valor inferior ao mínimo | Rejeitado | Aprovado |
| TV04 | 29 | Rejeitar valor superior ao máximo | Rejeitado | Aprovado |
| TV05 | 3 | Aceitar limite mínimo | Aceite | Aprovado |
| TV06 | 28 | Aceitar limite máximo | Aceite | Aprovado |
| TV07 | Opção 7 | Rejeitar opção inválida | Rejeitada | Aprovado |
| TV08 | Opção 0 | Aceitar opção válida | Aceite | Aprovado |

## Correção de Erros

Durante a revisão do código, foi identificado um problema
na função calculo_soma_media_d().

Quando não existiam elementos divisíveis pelo divisor
introduzido, o programa tentava calcular a média de uma
lista vazia, provocando uma exceção ZeroDivisionError.

A correção consistiu em devolver None quando a lista
de elementos divisíveis estivesse vazia:

    if len(divisivel) == 0:
        return None

O programa principal verifica o valor devolvido e apresenta
uma mensagem informativa, permitindo continuar a execução.

Após a correção, os testes TF06 e TM06 produziram os
resultados esperados.

## Resumo dos Resultados

| Categoria | Realizados | Aprovados | Reprovados | Taxa de sucesso |
|---|---:|---:|---:|---:|
| Testes funcionais | 9 | 9 | 0 | 100% |
| Testes matemáticos adicionais | 8 | 8 | 0 | 100% |
| Testes de validação | 8 | 8 | 0 | 100% |
| Total | 25 | 25 | 0 | 100% |

## Conclusão

Os 25 casos de teste realizados produziram os resultados
esperados.

Os resultados demonstram o funcionamento das operações
matemáticas, dos mecanismos de validação de entrada e
do tratamento das situações de erro analisadas.

Embora todos os testes realizados tenham sido bem-sucedidos,
estes não garantem a ausência de erros em todos os cenários
possíveis.

Como melhoria futura, poderá ser desenvolvida uma bateria
de testes automatizados para facilitar a verificação de
alterações posteriores ao código.

## Guia de Utilização

Para consultar as instruções de utilização da aplicação,
ver a página @ref utilizacao.
