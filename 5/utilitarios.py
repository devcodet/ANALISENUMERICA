import sympy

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


def confirmar_sistema(variaveis, funcoes):
    jacobiana = sympy.Matrix(funcoes).jacobian(variaveis)

    print("\nSISTEMA F(x) = 0:")
    for i, f in enumerate(funcoes, 1):
        print(f" [ f_{i}(x) = {f} ]")

    print("\nMATRIZ JACOBIANA J(x):")
    mostrar_matriz(jacobiana)

    resposta = input("\nCONFIRMAR? [S ou N]: ").strip().upper()
    while resposta not in ("S", "N"):
        resposta = input("ERRO. DIGITAR S ou N: ").strip().upper()

    return resposta == "S", jacobiana


def mostrar_matriz(M):
    texto = [[str(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]
    larguras = [max(len(texto[i][j]) for i in range(M.rows))
                for j in range(M.cols)]
    for linha in texto:
        celulas = ", ".join(c.rjust(w) for c, w in zip(linha, larguras))
        print(f"  [ {celulas} ]")


def mostrar_resultado(estado, k, x, erro, max_iter, eps, variaveis):
    if estado == "CONV_SAT":
        print(
            f"\nCRITERIO DE PARAGEM SATISFEITO NA ITERAÇÃO {k} (||x^(k) - x^(k-1)||_MAX < {eps:g}).")

    if estado == "MAX_ITER":
        print(
            f"\nATINGIDO O NÚMERO MÁXIMO DE ITERAÇÕES COM ({max_iter}) ITERACOES SEM SATISFAZER O CRITÉRIO DE PARAGEM.")
    if estado == "ERROR":
        print("\nMETODO NÃO PODE CONTINUAR.")

    print(f"\nULTIMA ITERACAO CALCULADA (k = {k}):")

    for v, valor in zip(variaveis, x):
        print(f"  {v} = {valor:.8f}")
    if erro is not None:
        print(f"  ||x^(k) - x^(k-1)||_MAX = {erro:.4e}")
