# G44_Programacao_Dinamica_PA-26.2

## Maior subsequência crescente

Grupo 44 — Projeto de Algoritmos (2026.2), módulo de programação dinâmica.

- Giovanni Dornelas — 232002664
- André Meyer — 231011097

Gravação: https://youtu.be/By89kcP3aSI

Dada uma sequência de números, o programa devolve a maior subsequência estritamente crescente. Os números escolhidos precisam manter a ordem original, mas não precisam estar lado a lado.

Em `3 1 4 2 5`, uma resposta é `3 4 5`. O `1` e o `2` ficam de fora. `1 2 5` e `1 4 5` também têm tamanho 3. O programa devolve uma delas.

Uma aplicação direta: preços de um ativo ao longo dos dias. A resposta é a maior sequência de dias em que o preço só sobe, pulando os dias que quebram essa subida.

### A regra

`comprimento[i]` é o tamanho da maior subsequência crescente que **termina** na posição `i`.

Todo número sozinho vale 1. Se algum número anterior é menor, dá para continuar a sequência daquele número:

```
comprimento[i] = 1 + max(comprimento[j])
```

o máximo é tomado entre os `j < i` com `valor[j] < valor[i]`. Se não existe tal `j`, o tamanho fica 1.

`anterior[i]` guarda qual `j` produziu esse máximo. No fim, o maior `comprimento[i]` é o tamanho da resposta. Seguir `anterior` de trás para a frente recupera os números.

Números iguais não se encadeiam: a subsequência é estritamente crescente. Em `1 2 2 3`, a resposta é `1 2 3`.

### O exemplo de mão

Sequência: `3 1 4 2 5`

```
i  valor  tamanho  vem de
0  3      1        -
1  1      1        -
2  4      2        0
3  2      2        1
4  5      3        2
```

O `4` é maior que o `3`, então a sequência que terminava no `3` cresce e passa a ter tamanho 2. O `5` é maior que o `4`, e aquela sequência tinha tamanho 2, então esta passa a ter tamanho 3.

O maior valor da coluna tamanho está na posição 4. A coluna "vem de" aponta `4 → 2 → 0`, ou seja, os valores `5`, `4`, `3`. Na ordem original: `3 4 5`.

O `2` também forma uma sequência de tamanho 2 (`1 2`), e o `5` poderia continuar qualquer uma das duas. É um empate: o laço visita a posição 2 antes da posição 3, e só um tamanho estritamente maior troca o `anterior` já escolhido. Por isso `anterior[4]` fica 2 e a resposta é `3 4 5`, não `1 2 5`.

### Complexidade

O laço de fora percorre as `n` posições. O de dentro olha só as anteriores. O número de pares `(i, j)` é `n(n − 1) / 2`.

- Tempo: Θ(n²)
- Espaço: Θ(n), para as listas `comprimento` e `anterior`
- Reconstruir a subsequência: Θ(n), no pior caso ela usa a sequência inteira

A força bruta monta cada um dos `2^n` subconjuntos e testa se está crescente. Montar e testar um subconjunto custa até `n` passos, então o tempo é Θ(n · 2^n). Ela confere a resposta em sequências curtas. A partir de `n = 20` essa conferência já passa de um milhão de subconjuntos.

### Como executar

Python 3.9 ou superior, sem bibliotecas externas. Os comandos rodam na pasta do projeto.

```bash
python3 testes.py
python3 main.py --demo
python3 main.py 3 1 4 2 5 --mostrar-tabela
python3 main.py --arquivo exemplos/precos.txt --mostrar-tabela
python3 experimentos.py
```

No Windows, troque `python3` por `python` (ou `py`).

`exemplos/precos.txt` tem os preços `100 90 95 110 105 120`. A subsequência é `90 95 110 120`. O `100` fica de fora: `100 110 120` só chega ao tamanho 3.

### Experimento

`python3 experimentos.py` usa inteiros aleatórios entre 0 e 100, com semente 42. Rode de novo ao escrever o relatório: o tamanho da resposta e a quantidade de pares são exatos; o milissegundo muda de computador.

Numa sequência de tamanho 12, a programação dinâmica e a força bruta devolveram tamanho 4.

Força bruta, mediana de 3 execuções:

| n | subconjuntos | ms |
| ---: | ---: | ---: |
| 8 | 256 | 0,1 |
| 10 | 1.024 | 0,7 |
| 12 | 4.096 | 3,2 |
| 14 | 16.384 | 14,7 |
| 16 | 65.536 | 61,3 |

Somar 2 em `n` multiplica os subconjuntos por 4. De `n = 12` em diante o tempo acompanha: 3,2 ms, 14,7 ms, 61,3 ms.

Programação dinâmica, mediana de 3 execuções:

| n | pares (i, j) | ms | ms / ms(n/2) |
| ---: | ---: | ---: | ---: |
| 250 | 31.125 | 0,7 | — |
| 500 | 124.750 | 2,8 | 4,21 |
| 1000 | 499.500 | 12,2 | 4,32 |
| 2000 | 1.999.000 | 46,5 | 3,82 |

Quando `n` dobra, a quantidade de pares quadruplica e a razão do tempo fica perto de 4.

### Arquivos

| arquivo | papel |
| --- | --- |
| `subsequencia.py` | a tabela, a reconstrução e a força bruta |
| `main.py` | linha de comando e a demonstração (`--demo`) com os dois exemplos |
| `experimentos.py` | comparação e crescimento do tempo |
| `testes.py` | o exemplo de mão e a conferência com a força bruta |
| `exemplos/precos.txt` | os preços do segundo exemplo |
