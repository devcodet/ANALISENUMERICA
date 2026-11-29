from sympy import symbols, lambdify, sympify
from utilitarios import traduzir
import math
x = symbols("x")


def ler_dados():
    while True:
        modo = input(
            "Tabela (T) ou Expressão (E)?: ").strip().lower()

        if (modo not in ("t", "e")):
            raise ValueError(
                "Opção Invalida! Os pontos tem que ser dados por uma Tabela (T) ou por uma expressão (E)")

        if modo == "t":
            X = ler_numeros(input("Valores de X (separados por espaços): "))
            Y = ler_numeros(input("Valores de Y (separados por espaços): "))

            if len(X) != len(Y):
                raise ValueError("x e y têm de ter o mesmo número de valores.")
        else:
            if modo == "e":
                primeiro_x = float(input("1º X: ").replace(",", "."))
                ultimo_x = float(input("Último X: ").replace(",", "."))
                n = int(input("Número de subintervalos: "))
                if n < 1:
                    raise ValueError(
                        "O número de subintervalos tem de ser >= 1.")
                X = [primeiro_x + i *
                     (ultimo_x - primeiro_x) / n for i in range(n + 1)]
                f, exp = ler_funcao()

                Y = []
                for x in X:
                    Y.append(f(x))

        if len(X) < 2:
            raise ValueError("São precisos pelo menos 2 pontos.")

        return X, Y


def passo_constante(X):
    h = X[1] - X[0]
    if h <= 0:
        raise ValueError("Os valores de x têm de ser crescentes.")
    for i in range(1, len(X) - 1):
        if abs((X[i + 1] - X[i]) - h) > 1e-9 * max(1.0, abs(h)):
            raise ValueError(
                "Os valores de x têm de ser igualmente espaçados.")
    return h


def ler_numero_unico(prompt):
    while True:
        entrada = input(prompt).strip().replace(",", ".")
        try:
            return float(entrada)
        except ValueError:
            print("Por favor, insira um número válido.")


def ler_numeros(texto):
    return [float(v.replace(",", ".")) for v in texto.split()]


def ler_funcao():
    while True:
        texto = input("Função/equação (ex.: x^3 - 2*x - 5  ou  cos(x) = x): ")
        texto = traduzir(texto.strip()).replace("==", "=")

        if texto.lower().startswith("f(x)"):
            texto = texto[4:].lstrip("= ")

        try:
            if texto.count("=") == 1:
                esquerda, direita = texto.split("=")
                expressao = sympify(esquerda) - sympify(direita)
            else:
                expressao = sympify(texto)

            if expressao.free_symbols - {x}:
                print("\nSó pode usar a variável x.")
                continue

            f = lambdify(x, expressao, "math")
            return f, expressao
        except Exception:
            # Texto inválido (parênteses por fechar, nomes desconhecidos, etc.)
            print("\nFunção inválida. Exemplo: x^3 - 2*x - 5")


def ler_tipo_de_formula(fechadas, abertas):
    while True:
        tipo = input("\nFórmula Fechada (F) ou Aberta (A)? ").strip().upper()

        if tipo not in ("F", "A"):
            print("Responda 'F' (Fechada) ou 'A' (Aberta).")
            continue

        validos = fechadas if tipo == "F" else abertas
        nome = "fechadas" if tipo == "F" else "abertas"
        singular = "fechada" if tipo == "F" else "aberta"

        if not validos:
            print(f"Nenhuma fórmula {singular} é aplicável neste intervalo. "
                  "Escolha o outro tipo.")
            continue

        lista = ", ".join(map(str, validos))
        while True:
            try:
                n = int(
                    input(f"Valor de n (fórmulas {nome} aplicáveis: {lista}): "))
            except ValueError:
                print("Introduza um número inteiro.")
                continue
            if n in validos:
                return tipo, n
            print(f"A fórmula {singular} com n = {n} não é aplicável. "
                  f"Use um destes val ores: {lista}.")


def ler_intervalo_integracao(xs):
    while True:
        limite_inferior = ler_numero_unico(
            f"Limite inferior ({xs[0]:g} a {xs[-1]:g}): ")
        limite_superior = ler_numero_unico(
            f"Limite superior ({xs[0]:g} a {xs[-1]:g}): ")

        i = indice_de_x(xs, limite_inferior)
        j = indice_de_x(xs, limite_superior)

        if i is None or j is None:
            print("Os limites têm de ser pontos da tabela.")
        elif i >= j:
            print("O limite inferior tem de ser menor que o superior.")
        else:
            return i, j


def indice_de_x(xs, valor: float):
    for k, xk in enumerate(xs):
        if math.isclose(xk, valor, rel_tol=1e-9, abs_tol=1e-12):
            return k
    return None


def ler_continuacao():
    print("SELECIONE A OPÇÃO")
    print("1 - Usar outra fórmula no mesmo intervalo")
    print("2 - Escolher outro intervalo da mesma tabela")
    print("3 - Começar com novos dados")
    print("0 - Terminar o programa")
    while True:
        op = input("Opção: ").strip()
        if op in ("0", "1", "2", "3"):
            return op
        print("Opção inválida. Escolha 0, 1, 2 ou 3.")
