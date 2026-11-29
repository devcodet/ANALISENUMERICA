FECHADAS = {
    1: "Regra do Trapezio",
    2: "Regra de Simpson",
    3: "Regra de Simpson dos Três Oitavos",
    4: "Regra de Boole",
}

N_FECHADAS = (1, 2, 3, 4)


def newton_cotes_fechada(ys, h, n):
    """Blocos de n subintervalos. Devolve None se N não for múltiplo de n."""
    N = len(ys) - 1
    if N % n != 0:
        return None

    match n:
        case 1:
            regra = regra_do_trapezio
        case 2:
            regra = regra_de_simpson
        case 3:
            regra = regra_de_simpson_dos_tres_oitavos
        case 4:
            regra = regra_de_boole
        case _:
            raise ValueError(f"Fórmula fechada inexistente: n = {n}.")

    return sum(regra(h, *ys[i:i + n + 1]) for i in range(0, N, n))


def regra_do_trapezio(h, f0, f1):
    """Fechada, n = 1:  h/2 * (f0 + f1)"""
    return h / 2 * (f0 + f1)


def regra_de_simpson(h, f0, f1, f2):
    """Fechada, n = 2 (Simpson 1/3):  h/3 * (f0 + 4 f1 + f2)"""
    return h / 3 * (f0 + 4 * f1 + f2)


def regra_de_simpson_dos_tres_oitavos(h, f0, f1, f2, f3):
    """Fechada, n = 3 (Simpson 3/8):  3h/8 * (f0 + 3 f1 + 3 f2 + f3)"""
    return 3 * h / 8 * (f0 + 3 * f1 + 3 * f2 + f3)


def regra_de_boole(h, f0, f1, f2, f3, f4):
    """Fechada, n = 4 (Boole):  2h/45 * (7 f0 + 32 f1 + 12 f2 + 32 f3 + 7 f4)"""
    return 2 * h / 45 * (7 * f0 + 32 * f1 + 12 * f2 + 32 * f3 + 7 * f4)


def obter_nome_fechada(n: int) -> str:
    return FECHADAS[n]
