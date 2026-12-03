import math
from newtoncotesfechada import obter_nome_fechada, obter_ns_fechadas, newton_cotes_fechada
from newtoncotesaberta import obter_nome_aberta, obter_ns_abertas, newton_cotes_aberta

TRADUCOES = {
    # seno
    "seno": "sin", "sen": "sin", "sine": "sin",
    # cosseno
    "cosseno": "cos", "coseno": "cos", "cosine": "cos",
    # tangente
    "tangente": "tan", "tangent": "tan", "tg": "tan",
    # secante
    "secante": "sec", "secant": "sec",
    # cossecante
    "cossecante": "csc", "cosecante": "csc", "cosecant": "csc", "cscante": "csc",
    # cotangente
    "cotangente": "cot", "cotangent": "cot", "ctg": "cot",
    # logaritmo natural
    "ln": "log", "Ln": "log", "LN": "log",
    "logn": "log", "Log": "log", "LOG": "log",
    # número de Euler (só na forma e^x)
    "e**": "E**",
}


def traduzir(texto):
    texto = texto.replace("^", "**")
    for antigo in sorted(TRADUCOES, key=len, reverse=True):
        texto = texto.replace(antigo, TRADUCOES[antigo])
    return texto


def verificar_formulas_aplicaveis(amplitude):
    fechadas = [n for n in obter_ns_fechadas() if amplitude % n == 0]
    abertas = [n for n in obter_ns_abertas() if amplitude % (n + 2) == 0]
    return fechadas, abertas


def mostrar_aplicabilidade(amplitude, fechadas, abertas):

    print("\n")
    print("FECHADAS")
    for n in obter_ns_fechadas():
        nome = obter_nome_fechada(n)
        if n in fechadas:
            print(f"{nome} com n = {n} é aplicável!")
        else:
            print(
                f"{nome} com n = {n} não é aplicável! (porque {amplitude} não é múltiplo de {n})")

    print("\n")
    print("ABERTAS")
    for n in obter_ns_abertas():
        nome = obter_nome_aberta(n)
        if n in abertas:
            print(f"{nome} com n = {n} é aplicável!")
        else:
            print(
                f"{nome} com n = {n} não é aplicável! (porque {amplitude} não é múltiplo de {n + 2})")


def calcular_e_mostrar(tipo, n, ys, h, limite_inferior, limite_superior, f):
    if tipo == "F":
        resultado = newton_cotes_fechada(ys, h, n)
        nome = obter_nome_fechada(n)
    else:
        resultado = newton_cotes_aberta(ys, h, n)
        nome = obter_nome_aberta(n)

    mensagem = f"{nome} com N = {n} no intervalo [{limite_inferior:g}, {limite_superior:g}]: Resultado do valor do integral ≈ {resultado:.6g}"

    if (f != None):
        mensagem += f" (sendo que f(x) = {f})"

    print("\n")
    print(mensagem)


def nos_utilizados(tipo, n, i, j):
    if tipo == "F":
        return [list(range(k, k + n + 1)) for k in range(i, j, n)]
    return [list(range(k + 1, k + n + 2)) for k in range(i, j, n + 2)]


def mostrar_nos(tipo, n, xs, ys, i, j):
    blocos = nos_utilizados(tipo, n, i, j)
    distintos = sorted({k for bloco in blocos for k in bloco})
    print(f"\nNÓS UTILIZADOS: ({len(distintos)}}):")
    for k in distintos:
        print(f"  x{k} = {xs[k]:g}  (y = {ys[k]:g})")

    print("\n")
