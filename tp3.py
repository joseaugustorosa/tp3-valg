# TP3 - recursao e ordenacao

import os
import math
import random

# 1
def mult(x, y):
    print("mult(%s,%s)" % (x, y))
    if y == 0:
        print("  base -> 0")
        return 0
    resultado = x + mult(x, y - 1)
    print("  volta %s" % resultado)
    return resultado


# 2
def factor(x, menur=2):
    if x <= 1 or x < 0:
        return []
    limite = int(math.isqrt(x))
    if menur > limite:
        return [x]
    if x % menur == 0:
        return [menur] + factor(x // menur, menur)
    return factor(x, menur + 1)


# 3
def power(x, y):
    if y == 0:
        return 1
    if y < 0:
        if x == 0:
            raise ValueError("0^-y indefinido")
        return 1.0 / power(x, -y)
    return x * power(x, y - 1)


# 4
def percorrer_diretorio(camihno, nivel=0):
    espasu = "  " * nivel
    try:
        itenz = sorted(os.listdir(camihno))
    except OSError as e:
        print(espasu + "erro: " + str(e))
        return
    for nom in itenz:
        caminho_complto = os.path.join(camihno, nom)
        if os.path.isfile(caminho_complto):
            print(espasu + nom)
        elif os.path.isdir(caminho_complto):
            print(espasu + nom + "/")
            percorrer_diretorio(caminho_complto, nivel + 1)


# 5
def teams(c, k):
    canditados = "".join(sorted(set(c)))
    if k == 0:
        return [""]
    if k > len(canditados):
        return []
    restu = canditados[1:]
    return [canditados[0] + s for s in teams(restu, k - 1)] + teams(restu, k)


# 6
def knapsack(alvu, pesos, i=0):
    if alvu == 0:
        return [[]]
    if i >= len(pesos) or alvu < 0:
        return []
    p = pesos[i]
    cum_pezo = [[p] + t for t in knapsack(alvu - p, pesos, i + 1)]
    return cum_pezo + knapsack(alvu, pesos, i + 1)


# 8
contador_co = 0
contaodr_co_memo = 0
_cashe_co = {}


def coef_binomial(n, k):
    global contador_co
    contador_co += 1
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return coef_binomial(n - 1, k - 1) + coef_binomial(n - 1, k)


def coef_binomial_memo(n, k):
    global contaodr_co_memo
    contaodr_co_memo += 1
    chavi = (n, k)
    if chavi in _cashe_co:
        return _cashe_co[chavi]
    if k < 0 or k > n:
        valr = 0
    elif k == 0 or k == n:
        valr = 1
    else:
        valr = coef_binomial_memo(n - 1, k - 1) + coef_binomial_memo(n - 1, k)
    _cashe_co[chavi] = valr
    return valr


def reset_co():
    global contador_co, contaodr_co_memo, _cashe_co
    contador_co = 0
    contaodr_co_memo = 0
    _cashe_co.clear()


# particao unica: stats=None nao conta
def particionar(listinha, inic, fiim, stats=None):
    pevo = listinha[fiim]
    i = inic - 1
    for j in range(inic, fiim):
        if stats is not None:
            stats["comps"] += 1
        if listinha[j] <= pevo:
            i += 1
            listinha[i], listinha[j] = listinha[j], listinha[i]
            if stats is not None and i != j:
                stats["copias"] += 3
    if stats is not None:
        stats["comps"] += 1
    if i + 1 != fiim:
        listinha[i + 1], listinha[fiim] = listinha[fiim], listinha[i + 1]
        if stats is not None:
            stats["copias"] += 3
    return i + 1


# 9
def quicksort(arr):
    vett = list(arr)

    def rec(inic, fiim):
        if inic < fiim:
            q = particionar(vett, inic, fiim)
            rec(inic, q - 1)
            rec(q + 1, fiim)

    rec(0, len(vett) - 1)
    return vett


# 10
def quicksort_instrumentado(arr):
    vett = list(arr)
    estads = {"comps": 0, "copias": 0}

    def rec(inic, fiim):
        if inic < fiim:
            q = particionar(vett, inic, fiim, estads)
            rec(inic, q - 1)
            rec(q + 1, fiim)

    rec(0, len(vett) - 1)
    return vett, estads


# 11
def quickselect(arr, k):
    vett = list(arr)

    def rec(inic, fiim):
        if inic == fiim:
            return vett[inic]
        q = particionar(vett, inic, fiim)
        if k == q:
            return vett[q]
        if k < q:
            return rec(inic, q - 1)
        return rec(q + 1, fiim)

    return rec(0, len(vett) - 1)


def quickselect_instrumentado(arr, k):
    vett = list(arr)
    estads = {"comps": 0, "copias": 0}

    def rec(inic, fiim):
        if inic == fiim:
            return vett[inic], estads
        q = particionar(vett, inic, fiim, estads)
        if k == q:
            return vett[q], estads
        if k < q:
            return rec(inic, q - 1)
        return rec(q + 1, fiim)

    return rec(0, len(vett) - 1)


if __name__ == "__main__":
    print("=== 1 mult(3,4) ===")
    print("resultado", mult(3, 4), "(soma no retorno)\n")

    print("=== 2 factor ===")
    for n in [0, 1, 12, 17, -5, 100]:
        print(n, "->", factor(n))

    print("\n=== 3 power ===")
    print(power(2, 10), power(2, -3), power(-2, 3))

    print("\n=== 4 pasta deste arquivo ===")
    percorrer_diretorio(os.path.dirname(os.path.abspath(__file__)) or ".")

    print("\n=== 5 teams ===")
    print(teams("abcd", 2))

    print("\n=== 6 knapsack 10 ===")
    print(knapsack(10, [2, 3, 5, 7]))

    print("\n=== 8 binomial ===")
    reset_co()
    print("C(12,6)", coef_binomial(12, 6), "chamadas", contador_co)
    reset_co()
    print("C(12,6)", coef_binomial_memo(12, 6), "chamadas", contaodr_co_memo)

    print("\n=== 9 quicksort ===")
    print(quicksort([5, 1, 4, 2, 8]))
    print(quicksort([5, 4, 3, 2, 1]))
    aleatrior = [random.randint(1, 50) for _ in range(8)]
    print("aleat", aleatrior, "->", quicksort(aleatrior))

    print("\n=== 10 instrumentado ===")
    for rotulo, v in [
        ("ord", list(range(8))),
        ("inv", list(range(7, -1, -1))),
        ("ale", [random.randint(1, 99) for _ in range(8)]),
    ]:
        _, estads = quicksort_instrumentado(list(v))
        print(rotulo, v, estads)

    print("\n=== 11 mediana ===")
    dadus = [12, 3, 5, 7, 19, 1]
    meiu = len(dadus) // 2
    print(dadus, "indice", meiu, "->", quickselect(dadus, meiu))

    print("\n=== 12 comparar ===")
    vetorr = [30, 10, 50, 20, 40]
    _, est1 = quicksort_instrumentado(list(vetorr))
    valr, est2 = quickselect_instrumentado(list(vetorr), 2)
    print(vetorr)
    print("sort", est1)
    print("sel ", est2, "k-esimo", valr)
