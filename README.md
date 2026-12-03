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
| 2 | Percentagem de valores acima da média |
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

## Tecnologias Utilizadas

- Python
- Git
- GitHub
- Doxygen
- Markdown

## Informação Académica

- Universidade da Beira Interior (UBI)
- Unidade Curricular: Laboratórios de Informática
- Ano Letivo: 2026/2027
- Docente: Tiago Roxo

## Versão

26/27
