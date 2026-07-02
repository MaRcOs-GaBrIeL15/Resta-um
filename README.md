# 🧩 Resta Um - Solução com Backtracking em Python

Este projeto implementa um solucionador para o jogo **Resta Um (Peg Solitaire)** utilizando o algoritmo de **Backtracking**. O programa recebe um estado inicial do tabuleiro e tenta encontrar uma sequência de movimentos válida até restar apenas uma peça.

## 📌 Como funciona

O tabuleiro é representado por uma matriz onde:

- `"O"` representa uma peça.
- `" "` (espaço) representa uma posição vazia.

O algoritmo percorre todas as peças do tabuleiro e tenta realizar movimentos nas quatro direções:

- ⬆️ Cima
- ⬇️ Baixo
- ⬅️ Esquerda
- ➡️ Direita

Quando um movimento válido é encontrado:

1. A peça salta sobre outra peça.
2. A peça que foi pulada é removida.
3. A peça é posicionada na casa vazia.
4. O algoritmo continua recursivamente buscando a solução.

Caso aquele caminho não leve a uma solução, o algoritmo desfaz o movimento (**Backtracking**) e tenta outra possibilidade.

Quando resta apenas uma peça no tabuleiro, a solução é encontrada e todos os estados percorridos são exibidos no console.

## 🧠 Algoritmo utilizado

O projeto utiliza a técnica de **Backtracking**, que consiste em:

- Explorar todas as possibilidades de movimento.
- Avançar enquanto houver movimentos válidos.
- Desfazer movimentos quando um caminho não leva à solução.
- Continuar a busca até encontrar uma solução ou esgotar todas as possibilidades.

## 📂 Estrutura do código

### `mostrarMatriz(matriz)`

Exibe o estado atual do tabuleiro no console.

### `restaUm(matriz)`

Função principal da busca.

Responsável por:

- Contar a quantidade de peças.
- Percorrer todo o tabuleiro.
- Testar movimentos para cada peça.
- Verificar se a condição de vitória foi alcançada.

### `moveEVolta(matriz, matrizAtual, x, y, moveX, moveY)`

Responsável por:

- Verificar se um movimento é válido.
- Executar o movimento.
- Chamar a busca recursivamente.
- Desfazer o movimento caso ele não gere uma solução.

## 💻 Exemplo de saída

Caso exista uma solução:

```
[estado inicial]

↓

[estado após o primeiro movimento]

↓

...

↓

[estado final]

Resultado encontrado! Veja o caminho acima ^-^
```

Caso não exista solução:

```
Não foi possivel encontrar um resultado. Ou não tem nada na matriz ;-;
```

## 📚 Conceitos aplicados

- Python
- Matrizes
- Funções
- Recursão
- Backtracking
- Manipulação de listas

## 🚀 Trabalhos futuros

- Permitir que o usuário informe o tabuleiro.
- Interface gráfica.
- Melhorar a visualização do tabuleiro.
- Informar a quantidade de movimentos realizados.
- Otimizar a busca utilizando poda ou memorização de estados.
- Suportar diferentes tamanhos de tabuleiro.
