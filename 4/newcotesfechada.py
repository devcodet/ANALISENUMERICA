import sympy
from sympy.abc import x

FECHADAS = {
    1: "Regra do Trapezio",
    2: "Regra de Simpson",
    3: "Regra de Simpson dos Três Oitavos",
    4: "Regra de Boole",
}

N_FECHADAS = (1, 2, 3, 4)


def newton_cotes_fechada(fx: sympy.Expr, x0: float, h: float, n_total_subintervalos: int, sub_intervalo: int) -> float:
    if n_total_subintervalos % sub_intervalo != 0:
        return None

    match sub_intervalo:
        case 1:
            regra = regra_do_trapezio
        case 2:
            regra = regra_de_simpson
        case 3:
            regra = regra_de_simpson_dos_tres_oitavos
        case 4:
            regra = regra_de_boole
        case _:
            raise ValueError(f"n deve estar em {N_FECHADAS}.")

    total = 0.0
    for i in range(0, n_total_subintervalos, sub_intervalo):
        limite_inferior = calcular_x_i(x0, i, h)
        limite_superior = calcular_x_i(x0, i + sub_intervalo, h)
        total += float(regra(fx, limite_inferior, limite_superior))
    return total


def calcular_x_i(x0: float, i: int, h: float) -> float:
    return x0 + i * h


def calcular_h(x0: float, x1: float, n: int) -> float:
    if n <= 0:
        raise ValueError("n deve ser positivo em calcular_h (fechadas).")
    return (x1 - x0) / n


def regra_do_trapezio(fx: sympy.Expr, x0: float, x1: float) -> float:
    n = 1
    h = calcular_h(x0, x1, n)
    f_x0 = fx.subs(x, x0)
    f_x1 = fx.subs(x, x1)

    return (h / 2) * (f_x0 + f_x1)


def regra_de_simpson(fx: sympy.Expr, x0: float, x2: float) -> float:
    n = 2
    h = calcular_h(x0, x2, n)
    x1 = calcular_x_i(x0, 1, h)
    f_x0 = fx.subs(x, x0)
    f_x1 = fx.subs(x, x1)
    f_x2 = fx.subs(x, x2)

    return (h / 3) * (f_x0 + 4 * f_x1 + f_x2)


def regra_de_simpson_dos_tres_oitavos(fx: sympy.Expr, x0: float, x3: float) -> float:
    n = 3
    h = calcular_h(x0, x3, n)
    x1 = calcular_x_i(x0, 1, h)
    x2 = calcular_x_i(x0, 2, h)
    f_x0 = fx.subs(x, x0)
    f_x1 = fx.subs(x, x1)
    f_x2 = fx.subs(x, x2)
    f_x3 = fx.subs(x, x3)

    return (3 * h / 8) * (f_x0 + 3*f_x1 + 3*f_x2 + f_x3)


def regra_de_boole(fx: sympy.Expr, x0: float, x4: float) -> float:
    n = 4
    h = calcular_h(x0, x4, n)
    x1 = calcular_x_i(x0, 1, h)
    x2 = calcular_x_i(x0, 2, h)
    x3 = calcular_x_i(x0, 3, h)
    f_x0 = fx.subs(x, x0)
    f_x1 = fx.subs(x, x1)
    f_x2 = fx.subs(x, x2)
    f_x3 = fx.subs(x, x3)
    f_x4 = fx.subs(x, x4)

    return (2 * h / 45) * (7 * f_x0 + 32 * f_x1 + 12 * f_x2 + 32 * f_x3 + 7 * f_x4)


def obter_nome_fechada(n: int) -> str:
    return FECHADAS[n]
