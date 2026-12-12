import sympy
import numpy


def aplicar_metodo_newton(n, variaveis, funcoes, jacobiana, x0, max_iter, eps):
    F = sympy.lambdify(variaveis, sympy.Matrix(funcoes), modules="numpy")
    J = sympy.lambdify(variaveis, jacobiana, modules="numpy")

    cabecalho = (f"{'k':>6}" + "".join(f"{'x' + str(i):>17}" for i in range(1, n + 1))
                 + f"{'||x(k)-x(k-1)||_MAX':>24}")
    print("\n")
    print(cabecalho)
    print("-" * len(cabecalho))
    print(f"{0:>6}" + "".join(f"{v:17.8f}" for v in x0) + f"{'-':>24}")

    x = x0.astype(float)
    erro = None
    for k in range(1, max_iter + 1):
        try:
            with numpy.errstate(all="raise"):
                Fx = numpy.array(F(*x), dtype=float).reshape(-1)
                Jx = numpy.array(J(*x), dtype=float).reshape(n, n)

                if not (numpy.all(numpy.isfinite(Fx)) and numpy.all(numpy.isfinite(Jx))):
                    raise FloatingPointError

                if numpy.linalg.matrix_rank(Jx) < n:
                    print(f"\nMATRIZ JACOBIANA É SINGULAR em x^({k - 1})")
                    return "ERROR", k - 1, x, erro

                dx = numpy.linalg.solve(Jx, -Fx)
                x_novo = x + dx

                if not numpy.all(numpy.isfinite(x_novo)):
                    raise FloatingPointError

        except (ArithmeticError, ValueError, TypeError):
            print(f"\nERRO NUMERICO NA ITERAÇÃO {k}")
            return "ERROR", k - 1, x, erro

        erro = float(numpy.max(numpy.abs(x_novo - x)))
        x = x_novo

        print(f"{k:>6}" + "".join(f"{v:17.8f}" for v in x) + f"{erro:>24.4e}")

        if erro < eps:
            return "CONV_SAT", k, x, erro
    return "MAX_ITER", max_iter, x, erro
