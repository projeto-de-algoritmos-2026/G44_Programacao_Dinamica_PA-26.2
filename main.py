from __future__ import annotations

import argparse
import sys

from subsequencia import (
    formatar_resultado,
    formatar_tabela,
    maior_subsequencia_crescente,
)


EXEMPLO = [3, 1, 4, 2, 5]
PRECOS = [100, 90, 95, 110, 105, 120]


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Maior subsequência estritamente crescente, "
            "por programação dinâmica."
        )
    )
    parser.add_argument(
        "numeros",
        nargs="*",
        type=int,
        help="A sequência, número por número. Ex.: 3 1 4 2 5",
    )
    parser.add_argument(
        "--arquivo",
        help="Arquivo com os números separados por espaço ou linha.",
    )
    parser.add_argument(
        "--mostrar-tabela",
        action="store_true",
        help="Mostra o tamanho que termina em cada posição.",
    )
    parser.add_argument(
        "--demo",
        action="store_true",
        help="Roda o exemplo de mão e o exemplo dos preços.",
    )
    return parser


def main(argumentos: list[str] | None = None) -> int:
    parser = construir_parser()
    opcoes = parser.parse_args(argumentos)
    if opcoes.demo:
        executar_demo()
        return 0

    try:
        valores = obter_valores(opcoes)
    except (OSError, ValueError) as erro:
        print(f"Erro: {erro}", file=sys.stderr)
        return 2

    resultado = maior_subsequencia_crescente(valores)
    print(formatar_resultado(resultado))
    if opcoes.mostrar_tabela:
        print()
        print(formatar_tabela(resultado))
    return 0


def executar_demo() -> None:
    mostrar(EXEMPLO)
    print()
    mostrar(PRECOS)


def mostrar(valores: list[int]) -> None:
    resultado = maior_subsequencia_crescente(valores)
    print(" ".join(str(valor) for valor in valores))
    print(formatar_tabela(resultado))
    print(formatar_resultado(resultado))


def obter_valores(opcoes: argparse.Namespace) -> list[int]:
    if opcoes.arquivo and opcoes.numeros:
        raise ValueError("Use os números no comando ou um arquivo, não os dois.")
    if opcoes.arquivo:
        with open(opcoes.arquivo, encoding="utf-8") as arquivo:
            texto = arquivo.read()
        pedacos = texto.split()
        if not pedacos:
            raise ValueError(f"Nenhum número em {opcoes.arquivo}.")
        try:
            return [int(pedaco) for pedaco in pedacos]
        except ValueError as erro:
            raise ValueError(
                f"Há algo que não é um inteiro em {opcoes.arquivo}."
            ) from erro
    if not opcoes.numeros:
        raise ValueError(
            "Informe a sequência, um arquivo com --arquivo, ou rode --demo."
        )
    return list(opcoes.numeros)


if __name__ == "__main__":
    sys.exit(main())
