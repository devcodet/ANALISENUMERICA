ABERTAS = {
    0: "Regra do Ponto Médio",
    1: "Regra Aberta dos Dois Pontos",
    2: "Regra de Milne",
    3: "Regra dos Quatro Pontos",
}


def newton_cotes_aberta(ys, h, n):
    N = len(ys) - 1

    passo = n + 2

    if N % passo != 0:
        return None

    match n:
        case 0:
            regra = regra_do_ponto_medio
        case 1:
            regra = regra_aberta_de_dois_pontos
        case 2:
            regra = regra_de_milne
        case 3:
            regra = regra_aberta_de_quatro_pontos
        case _:
            raise ValueError(f"Fórmula aberta não existe: n = {n}.")

    return sum(regra(h, *ys[i + 1:i + n + 2]) for i in range(0, N, passo))


def regra_do_ponto_medio(h, f1):
    return 2 * h * f1


def regra_aberta_de_dois_pontos(h, f1, f2):
    return 3 * h / 2 * (f1 + f2)


def regra_de_milne(h, f1, f2, f3):
    return 4 * h / 3 * (2 * f1 - f2 + 2 * f3)


def regra_aberta_de_quatro_pontos(h, f1, f2, f3, f4):
    return 5 * h / 24 * (11 * f1 + f2 + f3 + 11 * f4)


def obter_nome_aberta(n: int) -> str:
    return ABERTAS[n]


def obter_ns_abertas() -> tuple: return tuple(ABERTAS)
