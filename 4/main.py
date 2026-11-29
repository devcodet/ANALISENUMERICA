from leitura import ler_dados, ler_intervalo_integracao, ler_tipo_de_formula, passo_constante, ler_continuacao
from escrita import mostrar_tabela
from utilitarios import formulas_aplicaveis, mostrar_aplicabilidade, calcular_e_mostrar


def main():
    while True:
        xs, ys = ler_dados()
        h = passo_constante(xs)

        N = len(xs) - 1
        mostrar_tabela(xs, ys)
        print(f"\nh = {h:g}, {N} subintervalo(s), x de {xs[0]:g} a {xs[-1]:g}")

        while True:
            op = executar_no_intervalo(xs, ys, h, N)
            if op != "2":
                break

        if op != "3":
            break


def executar_no_intervalo(xs, ys, h, N):
    limite_inferior, limite_superior = ler_intervalo_integracao(xs)
    M = limite_superior - limite_inferior
    ys_ab = ys[limite_inferior:limite_superior + 1]

    print(
        f"\nIntervalo [{xs[limite_inferior]:g}, {xs[limite_superior]:g}]: {M} subintervalo(s) com h = {h:g}")

    fechadas, abertas = formulas_aplicaveis(M)
    mostrar_aplicabilidade(M, fechadas, abertas)

    while True:
        tipo, n = ler_tipo_de_formula(fechadas, abertas)
        calcular_e_mostrar(tipo,
                           n,
                           ys_ab,
                           h,
                           xs[limite_inferior],
                           xs[limite_superior])
        op = ler_continuacao()

        if op != "1":
            return op


if __name__ == "__main__":
    try:
        main()
    except (ValueError, SyntaxError, NameError, ZeroDivisionError) as e:
        print(f"Erro: {e}")
