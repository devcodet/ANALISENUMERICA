from utilitarios import traduzir
from sympy import lambdify, sympify
import sympy
import numpy
import math


def ler_criterio_paragem(anterior=None):
    max_ant, eps_ant = anterior if anterior else (None, None)
    if anterior:
        print("(Enter para manter o valor anterior.)")

    texto = "\nNUMERO MAXIMO DE ITERAÇÕES [inteiro >= 1"
    texto += f", Enter = {max_ant}]: " if anterior else "]: "

    while True:
        resposta = input(texto).strip()
        if resposta == "" and anterior:
            max_iter = max_ant
            break
        try:
            max_iter = int(resposta)
            if max_iter < 1:
                raise ValueError
            break
        except ValueError:
            print("TEM QUE SER UM INTEIRO MAIOR OU IGUAL A 1.\n")

    while True:
        texto2 = "\nTOLERANCIA ABSOLUTA eps [real > 0"
        texto2 += f", Enter = {eps_ant:g}]: " if anterior else "]: "
        resposta = input(texto2).strip()
        if resposta == "" and anterior:
            eps = eps_ant
            break
        try:
            eps = transformar_para_numero(resposta)
            if eps <= 0:
                raise ValueError
            break
        except ValueError:
            print("TEM QUE SER UM NÚMERO REAL MAIOR DO QUE 0.\n")
    return max_iter, eps


def ler_aproximacao_inicial(n, anterior=None):
    print(f"\nAPROXIMAÇÃO INICIAL (x^(0)) - {n} INCÓGNITAS")
    texto = f"\nx^(0) [INTRODUZA {n} NUMERO(S)"

    if anterior is not None:
        print("(Enter para manter o valor anterior.)")
        texto += ", Enter = " + " ".join(f"{v:g}" for v in anterior)
    texto += "]: "

    while True:
        resposta = input(texto)

        if resposta.strip() == "" and anterior is not None:
            return anterior

        partes = resposta.split()

        if len(partes) != n:
            print(f"OS NUMEROS TÊM QUE SER {n}.\n")
            continue

        try:
            return numpy.array([transformar_para_numero(p) for p in partes])
        except ValueError:
            print("ERRO: TODOS OS VALORES TEM QUE SER NUMEROS\n")


def ler_sistema_equacoes():
    n = ler_n_equacoes_n_incognitas()

    variaveis = [sympy.Symbol(f"x{i + 1}") for i in range(n)]
    funcoes = [ler_funcao(i + 1, variaveis) for i in range(n)]

    return n, variaveis, funcoes


def ler_n_equacoes_n_incognitas():
    while True:
        try:
            n = int(input("NUMERO DE EQUAÇÕES E INCÓGNITAS [inteiro >= 1]: "))
            if n >= 1:
                return n
        except ValueError:
            pass
        print("TEM QUE SER UM INTEIRO MAIOR OU IGUAL A 1.")


def ler_funcao(i, variaveis):
    locais = {str(v): v for v in variaveis}
    nomes = ", ".join(map(str, variaveis))
    while True:
        texto = input(f"f_{i}(x) [expressão nas variáveis {nomes}, ex: exp(x1) + x2 - 1] = ")
        texto = traduzir(texto.strip()).replace("==", "=")

        try:
            if texto.count("=") == 1:
                # É uma equação: esquerda = direita  ->  esquerda - direita
                esquerda, direita = texto.split("=")
                expressao = (sympify(esquerda, locals=locais)
                             - sympify(direita, locals=locais))
            else:
                expressao = sympify(texto, locals=locais)

            if expressao.free_symbols - set(variaveis):
                print(f"\nUTILIZAR SÓ AS VARIÁVEIS {nomes}.")
                continue
            return expressao
        except Exception:
            print("\nFunção inválida. Exemplo: exp(x1) + x2 - 1")


def ler_continuacao():
    print("\nO QUE PRETENDE FAZER?")
    print("1 - MUDAR APROXIMAÇÃO INICIAL OU CRITÉRIO DE PARAGEM (MESMO SISTEMA)")
    print("2 - NOVO SISTEMA")
    print("0 - TERMINAR")

    while True:
        op = input("OPÇÃO [0, 1 ou 2]:").strip()
        if op in ("0", "1", "2"):
            return op
        print("Opção inválida. Escolha 0, 1 ou 2.")


def transformar_para_numero(texto):
    valor = float(texto.replace(",", "."))
    if not math.isfinite(valor):
        raise ValueError
    return valor
