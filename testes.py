"""Conferências da maior subsequência crescente."""

from __future__ import annotations

import contextlib
import io
import random
import unittest

import main
from subsequencia import (
    formatar_resultado,
    formatar_tabela,
    maior_por_forca_bruta,
    maior_subsequencia_crescente,
)


class TesteSubsequencia(unittest.TestCase):
    def test_exemplo_de_mao(self) -> None:
        resultado = maior_subsequencia_crescente([3, 1, 4, 2, 5])
        self.assertEqual(resultado.comprimento, [1, 1, 2, 2, 3])
        self.assertEqual(resultado.anterior, [-1, -1, 0, 1, 2])
        self.assertEqual(resultado.subsequencia, [3, 4, 5])
        self.assertEqual(resultado.tamanho, 3)

    def test_exemplo_classico(self) -> None:
        resultado = maior_subsequencia_crescente([10, 9, 2, 5, 3, 7, 101, 18])
        self.assertEqual(resultado.subsequencia, [2, 5, 7, 101])
        self.assertEqual(resultado.tamanho, 4)

    def test_precos(self) -> None:
        resultado = maior_subsequencia_crescente([100, 90, 95, 110, 105, 120])
        self.assertEqual(resultado.subsequencia, [90, 95, 110, 120])

    def test_iguais_nao_entram_juntos(self) -> None:
        resultado = maior_subsequencia_crescente([1, 2, 2, 3])
        self.assertEqual(resultado.subsequencia, [1, 2, 3])

    def test_decrescente_tem_tamanho_um(self) -> None:
        resultado = maior_subsequencia_crescente([5, 4, 3, 2])
        self.assertEqual(resultado.tamanho, 1)
        self.assertEqual(resultado.subsequencia, [5])

    def test_um_elemento_e_vazia(self) -> None:
        self.assertEqual(maior_subsequencia_crescente([8]).subsequencia, [8])
        vazio = maior_subsequencia_crescente([])
        self.assertEqual(vazio.tamanho, 0)
        self.assertEqual(vazio.subsequencia, [])

    def test_bate_com_a_forca_bruta_e_e_subsequencia(self) -> None:
        gerador = random.Random(7)
        for tamanho in range(0, 12):
            valores = [gerador.randint(0, 15) for _ in range(tamanho)]
            resultado = maior_subsequencia_crescente(valores)
            bruta = maior_por_forca_bruta(valores)
            self.assertEqual(resultado.tamanho, len(bruta))
            self.assertEqual(len(resultado.subsequencia), resultado.tamanho)
            self.assertTrue(_crescente(resultado.subsequencia))
            self.assertTrue(_eh_subsequencia(resultado.subsequencia, valores))


class TesteSaida(unittest.TestCase):
    def test_formatar_resultado(self) -> None:
        resultado = maior_subsequencia_crescente([3, 1, 4, 2, 5])
        self.assertEqual(
            formatar_resultado(resultado), "Tamanho: 3\nSubsequência: 3 4 5"
        )
        vazio = maior_subsequencia_crescente([])
        self.assertEqual(
            formatar_resultado(vazio), "Tamanho: 0\nSubsequência: (vazia)"
        )

    def test_formatar_tabela(self) -> None:
        linhas = formatar_tabela(maior_subsequencia_crescente([3, 1, 4])).splitlines()
        self.assertEqual(linhas[0], "i  valor  tamanho  vem de")
        self.assertEqual(linhas[1].split(), ["0", "3", "1", "-"])
        self.assertEqual(linhas[3].split(), ["2", "4", "2", "0"])

    def test_main_com_arquivo(self) -> None:
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            codigo = main.main(["--arquivo", "exemplos/precos.txt"])
        self.assertEqual(codigo, 0)
        self.assertIn("Subsequência: 90 95 110 120", saida.getvalue())

    def test_main_sem_entrada_da_erro(self) -> None:
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(main.main([]), 2)


def _crescente(valores: list[int]) -> bool:
    return all(valores[i] < valores[i + 1] for i in range(len(valores) - 1))


def _eh_subsequencia(pequena: list[int], grande: list[int]) -> bool:
    posicao = 0
    for valor in grande:
        if posicao < len(pequena) and valor == pequena[posicao]:
            posicao += 1
    return posicao == len(pequena)


if __name__ == "__main__":
    unittest.main()
