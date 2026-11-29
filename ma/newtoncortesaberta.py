import sympy
from sympy.abc import x

ABERTAS = {
    0: "Regra do Ponto Médio",
    1: "Regra Aberta dos Dois Pontos",
    2: "Regra de Milne",
    3: "Regra dos Quatro Pontos",
}

N_ABERTAS = (0, 1, 2, 3)


def newton_cotes_aberta(fx: sympy.Expr, x_menos1: float, h: float, N: int, n: int) -> float:
    passo = n + 2
    if N % passo != 0:
        return None

    match n:
        case 0:
            regra = regra_do_ponto_medio
        case 1:
            regra = regra_do_n_1
        case 2:
            regra = regra_de_milne
        case 3:
            regra = regra_do_n_3
        case _:
            raise ValueError(f"n deve estar em {N_ABERTAS}.")

    total = 0.0
    for i in range(0, N, passo):
        limite_inferior = x_menos1 + i * h
        limite_superior = x_menos1 + (i + passo) * h
        total += float(regra(fx, limite_inferior, limite_superior))
    return total


def calcular_xi(x_menos1: float, i: int, h: float) -> float:
    x0 = x_menos1 + h
    if i == 0:
        return x0

    return x0 + i * h


def calcular_h(x_menos1: float, x_nmais1: float, n: int) -> float:
    return (x_nmais1 - x_menos1) / (n + 2)


def regra_do_ponto_medio(fx: sympy.Expr, x_menos1: float, x_nmais1: float) -> float:
    n = 0
    h = calcular_h(x_menos1, x_nmais1, n)
    x0 = calcular_xi(x_menos1, 0, h)

    f_x0 = fx.subs(x, x0)
    return 2 * h * f_x0


def regra_do_n_1(fx: sympy.Expr, x_menos1: float, x_nmais1: float) -> float:
    n = 1
    h = calcular_h(x_menos1, x_nmais1, n)
    x0 = calcular_xi(x_menos1, 0, h)
    x1 = calcular_xi(x_menos1, 1, h)
    f_x0 = fx.subs(x, x0)
    f_x1 = fx.subs(x, x1)
    return (3 * h / 2) * (f_x0 + f_x1)


def regra_de_milne(fx: sympy.Expr, x_menos1: float, x_nmais1: float) -> float:
    n = 2
    h = calcular_h(x_menos1, x_nmais1, n)
    x0 = calcular_xi(x_menos1, 0, h)
    x1 = calcular_xi(x_menos1, 1, h)
    x2 = calcular_xi(x_menos1, 2, h)
    f_x0 = fx.subs(x, x0)
    f_x1 = fx.subs(x, x1)
    f_x2 = fx.subs(x, x2)
    return (4 * h / 3) * (2 * f_x0 - f_x1 + 2 * f_x2)


def regra_do_n_3(fx: sympy.Expr, x_menos1: float, x_nmais1: float) -> float:
    n = 3
    h = calcular_h(x_menos1, x_nmais1, n)
    x0 = calcular_xi(x_menos1, 0, h)
    x1 = calcular_xi(x_menos1, 1, h)
    x2 = calcular_xi(x_menos1, 2, h)
    x3 = calcular_xi(x_menos1, 3, h)
    f_x0 = fx.subs(x, x0)
    f_x1 = fx.subs(x, x1)
    f_x2 = fx.subs(x, x2)
    f_x3 = fx.subs(x, x3)
    return (5 * h / 24) * (11 * f_x0 + f_x1 + f_x2 + 11 * f_x3)


def obter_nome_aberta(n: int) -> str:
    return ABERTAS[n]
