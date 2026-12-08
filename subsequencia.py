from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Resultado:
    valores: list[int]
    subsequencia: list[int]
    tamanho: int
    comprimento: list[int]
    anterior: list[int]
    fim: int


def maior_subsequencia_crescente(valores: list[int]) -> Resultado:
    n = len(valores)
    if n == 0:
        return Resultado([], [], 0, [], [], -1)

    comprimento = [1] * n
    anterior = [-1] * n

    for i in range(n):
        for j in range(i):
            if valores[j] < valores[i] and comprimento[j] + 1 > comprimento[i]:
                comprimento[i] = comprimento[j] + 1
                anterior[i] = j

    fim = 0
    for i in range(1, n):
        if comprimento[i] > comprimento[fim]:
            fim = i

    escolhidos: list[int] = []
    indice = fim
    while indice != -1:
        escolhidos.append(valores[indice])
        indice = anterior[indice]
    escolhidos.reverse()

    return Resultado(
        valores=list(valores),
        subsequencia=escolhidos,
        tamanho=comprimento[fim],
        comprimento=comprimento,
        anterior=anterior,
        fim=fim,
    )


def maior_por_forca_bruta(valores: list[int]) -> list[int]:
    n = len(valores)
    melhor: list[int] = []
    for mascara in range(1 << n):
        atual = [valores[i] for i in range(n) if mascara & (1 << i)]
        if len(atual) <= len(melhor):
            continue
        if all(atual[k] < atual[k + 1] for k in range(len(atual) - 1)):
            melhor = atual
    return melhor


def formatar_resultado(resultado: Resultado) -> str:
    if resultado.tamanho == 0:
        return "Tamanho: 0\nSubsequência: (vazia)"
    numeros = " ".join(str(valor) for valor in resultado.subsequencia)
    return f"Tamanho: {resultado.tamanho}\nSubsequência: {numeros}"


def formatar_tabela(resultado: Resultado) -> str:
    if not resultado.valores:
        return "(sequência vazia)"

    linhas = ["i  valor  tamanho  vem de"]
    for i, valor in enumerate(resultado.valores):
        origem = resultado.anterior[i]
        vem_de = "-" if origem < 0 else str(origem)
        linhas.append(
            f"{i:<2} {valor:<6} {resultado.comprimento[i]:<8} {vem_de}"
        )
    return "\n".join(linhas)
