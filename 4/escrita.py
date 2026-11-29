def mostrar_tabela(xs, ys):
    print("\nTABELA (X,Y):")
    print(f"  {'i':>3} | {'x_i':>14} | {'y_i':>16}")
    print("  " + "-" * 4 + "+" + "-" * 16 + "+" + "-" * 18)
    for i, (x, y) in enumerate(zip(xs, ys)):
        print(f"  {i:>3} | {x:>14.8g} | {y:>16.10g}")
