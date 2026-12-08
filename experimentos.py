from __future__ import annotations

import random
import statistics
import time

from subsequencia import maior_por_forca_bruta, maior_subsequencia_crescente

SEMENTE = 42
REPETICOES = 3


def main() -> None:
    print("Maior subsequência crescente. Semente 42.")
    print("Números inteiros aleatórios entre 0 e 100.")
    print()
    conferir_um_par()
    print()
    medir_forca_bruta()
    print()
    medir_programacao_dinamica()


def conferir_um_par() -> None:
    valores = sequencia(12, random.Random(SEMENTE))
    dinamica = maior_subsequencia_crescente(valores)
    bruta = maior_por_forca_bruta(valores)
    print(f"Sequência de tamanho 12: {' '.join(str(v) for v in valores)}")
    print(f"Programação dinâmica: tamanho {dinamica.tamanho}")
    print(f"Força bruta:          tamanho {len(bruta)}")
    if dinamica.tamanho != len(bruta):
        raise SystemExit("As versões divergiram.")
    print("Os dois tamanhos coincidem.")


def medir_forca_bruta() -> None:
    print("Força bruta: um subconjunto para cada máscara de bits.")
    print(f"{'n':>4} {'subconjuntos':>14} {'ms':>10}")
    anterior: float | None = None
    for n in (8, 10, 12, 14, 16):
        tempos = []
        for repeticao in range(REPETICOES):
            valores = sequencia(n, random.Random(SEMENTE + repeticao))
            inicio = time.perf_counter()
            maior_por_forca_bruta(valores)
            tempos.append((time.perf_counter() - inicio) * 1000)
        mediana = statistics.median(tempos)
        if anterior is None or anterior < 1:
            razao = ""
        else:
            razao = f"   ({mediana / anterior:.2f}x em relação a n = {n - 2})"
        print(f"{n:>4} {1 << n:>14} {mediana:>10.1f}{razao}")
        anterior = mediana


def medir_programacao_dinamica() -> None:
    print("Programação dinâmica. Mediana de 3 execuções.")
    print(f"{'n':>6} {'pares (i, j)':>14} {'ms':>10} {'ms / ms(n/2)':>14}")
    anterior: float | None = None
    for n in (250, 500, 1000, 2000):
        tempos = []
        for repeticao in range(REPETICOES):
            valores = sequencia(n, random.Random(SEMENTE + repeticao))
            inicio = time.perf_counter()
            maior_subsequencia_crescente(valores)
            tempos.append((time.perf_counter() - inicio) * 1000)
        mediana = statistics.median(tempos)
        pares = n * (n - 1) // 2
        if anterior is None:
            razao = "—"
        else:
            razao = f"{mediana / anterior:.2f}"
        print(f"{n:>6} {pares:>14} {mediana:>10.1f} {razao:>14}")
        anterior = mediana


def sequencia(tamanho: int, gerador: random.Random) -> list[int]:
    return [gerador.randint(0, 100) for _ in range(tamanho)]


if __name__ == "__main__":
    main()
