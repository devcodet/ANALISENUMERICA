import math
from newcotesfechada import obter_nome_fechada, newton_cotes_fechada
from newtoncortesaberta import obter_nome_aberta, newton_cotes_aberta

N_FECHADAS = (1, 2, 3, 4)
N_ABERTAS = (0, 1, 2, 3)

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


def formulas_aplicaveis(M):
    fechadas = [n for n in N_FECHADAS if M % n == 0]
    abertas = [n for n in N_ABERTAS if M % (n + 2) == 0]
    return fechadas, abertas


def mostrar_aplicabilidade(M, fechadas, abertas):
    print("FECHADAS")
    for n in N_FECHADAS:
        if n in fechadas:
            nome = obter_nome_fechada(n)
            print(f"{nome} com n = {n} é aplicável!")
        else:
            print(
                f"N={n}, Nenhuma é aplicável (porque {M} não é múltiplo de {n})")
    print("ABERTAS")
    for n in N_ABERTAS:
        if n in abertas:
            nome = obter_nome_aberta(n)
            print(f"{nome} com n = {n}: aplicável")
        else:
            print(
                f"N={n}, Nenhuma é aplicável (porque {M} não é múltiplo de {n + 2})")


def calcular_e_mostrar(tipo, n, ys, h, limite_inferior, limite_superior, f):
    if tipo == "F":
        resultado = newton_cotes_fechada(ys, h, n)
        nome = obter_nome_fechada(n)
    else:
        resultado = newton_cotes_aberta(ys, h, n)
        nome = obter_nome_aberta(n)

    print(
        f"\n {nome} com n={n} em [{limite_inferior:g}, {limite_superior:g}]: valor do integral de {f} ≈ {resultado:.10g}")


def pedir_continuacao():
    """Devolve '1' (outra fórmula), '2' (outro intervalo), '3' (novos dados) ou '0' (sair)."""
    print("\nO que pretende fazer a seguir?")
    print("  1 - Usar outra fórmula no mesmo intervalo")
    print("  2 - Escolher outro intervalo da mesma tabela")
    print("  3 - Começar com novos dados")
    print("  0 - Terminar o programa")
    while True:
        op = input("Opção: ").strip()
        if op in ("0", "1", "2", "3"):
            return op
        print("Opção inválida. Escolha 0, 1, 2 ou 3.")
