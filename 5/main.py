from leitura import ler_aproximacao_inicial, ler_sistema_equacoes, ler_criterio_paragem, ler_continuacao
from utilitarios import confirmar_sistema, mostrar_resultado
from newton import aplicar_metodo_newton


def main():
    print("MÉTODO DE NEWTON PARA SISTEMAS DE EQUAÇÕES NÃO LINEARES")
    opcao = "2"
    x0 = None
    criterio = None
    while opcao != "0":
        if opcao == "2":
            while True:
                n, variaveis, funcoes = ler_sistema_equacoes()

                corretos, jacobiana = confirmar_sistema(variaveis, funcoes)

                if corretos:
                    break

                print("\nREINTRODUZA O SISTEMA.")

            print("\nSISTEMA CONFIRMADO!")
            x0 = None

            print("\n SISTEMA DE EQUAÇÕES:")
            for i, f in enumerate(funcoes):
                print(f" [ F(x{i + 1}) = {f} ]")

            x0 = ler_aproximacao_inicial(n, x0)
            print("x^(0) =", " ".join(f"{v:g}" for v in x0))

            criterio = ler_criterio_paragem(criterio)
            max_iter, eps = criterio

            estado, k, x, erro = aplicar_metodo_newton(
                n,
                variaveis,
                funcoes,
                jacobiana,
                x0,
                max_iter,
                eps)

        mostrar_resultado(estado, k, x, erro, max_iter, eps, variaveis)
        opcao = ler_continuacao()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, SyntaxError, NameError, ZeroDivisionError) as e:
        print(f"Erro: {e}")
