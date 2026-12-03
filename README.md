# Trabalho Prático - Laboratórios de Informática

## Descrição do Projeto

Este projeto foi desenvolvido no âmbito da unidade curricular
de Laboratórios de Informática da Universidade da Beira Interior
(UBI), no ano letivo de 2026/2027.

O programa permite realizar diversas operações matemáticas
sobre vetores e matrizes de números inteiros, utilizando
a linguagem de programação Python.

## Requisitos

- Python 3
- Git
- Doxygen para a geração da documentação
- Graphviz para a geração de diagramas

## Validação dos Dados

O programa solicita um vetor com as seguintes características:

- Número de elementos: 14
- Valor mínimo: 3
- Valor máximo: 28
- Todos os elementos devem ser números inteiros.

## Funcionalidades

| Opção | Descrição |
|---|---|
| 1 | Quadrado dos elementos nos índices pares |
| 2 | Percentagem de valores estritamente acima da média |
| 3 | Determinação dos valores mais próximos de um alvo |
| 4 | Ordenação das metades por ordem crescente e decrescente |
| 5 | Soma e média dos elementos divisíveis por d |
| 6 | Multiplicação de uma matriz 2xN por um inteiro |
| 0 | Terminar o programa mediante confirmação |

## Estrutura do Projeto

    Labs/
    |-- main.py
    |-- README.md
    |-- Doxyfile
    |-- .gitignore
    |-- Imagens/
    |   |-- ubi.png
    |-- docs/
    |   |-- html/
    |   |-- latex/
    |-- src/
        |-- __init__.py
        |-- entrada.py
        |-- vetor.py
        |-- complementos.py

## Organização dos Módulos

| Ficheiro | Responsabilidade |
|---|---|
| main.py | Controlo da execução e apresentação do menu |
| entrada.py | Leitura e validação dos dados |
| vetor.py | Operações matemáticas sobre vetores e matrizes |
| complementos.py | Funções auxiliares da interface do utilizador |
| Doxyfile | Configuração da documentação |

## Execução do Programa

Na pasta principal do projeto, executar:

    python main.py

Em Linux, também é possível utilizar:

    python3 main.py

## Documentação

O código-fonte contém comentários estruturados para Doxygen,
incluindo descrições das funções, parâmetros e valores devolvidos.

Para gerar a documentação, executar:

    doxygen Doxyfile

A documentação HTML pode ser consultada através do ficheiro:

    docs/html/index.html

## Tratamento de Erros

O programa inclui mecanismos para:

- Rejeitar entradas que não sejam números inteiros.
- Rejeitar valores fora do intervalo permitido.
- Validar as opções do menu.
- Impedir a utilização de um divisor igual a zero.
- Tratar situações sem elementos divisíveis.
- Solicitar confirmação antes de terminar o programa.

## Testes e Validação

Foram realizados 25 casos de teste manuais para verificar
o funcionamento e a robustez da aplicação.

| Categoria | Testes realizados | Testes bem-sucedidos |
|---|---:|---:|
| Testes funcionais | 9 | 9 |
| Testes matemáticos adicionais | 8 | 8 |
| Testes de validação de entrada | 8 | 8 |
| Total | 25 | 25 |

Os testes incluíram situações normais, valores-limite,
entradas inválidas, empates, vetores de dimensão ímpar,
divisores negativos e multiplicação por zero.

Todos os casos de teste realizados produziram os resultados
esperados.

## Tecnologias Utilizadas

- Python
- Git
- GitHub
- Doxygen
- Graphviz
- Markdown

## Informação Académica

- Instituição: Universidade da Beira Interior (UBI)
- Unidade Curricular: Laboratórios de Informática
- Ano Letivo: 2026/2027
- Docente: Tiago Roxo
- Grupo: 4

## Elementos do Grupo

1. Nima Hesam
2. João Carlos Carvalho Gonçalves
3. Bernardo João Caçador Ribeiro
4. Rodrigo Frias Azevedo

## Versão

26/27

