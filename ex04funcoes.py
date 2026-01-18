def verifica_triangulo(a, b, c):
    if a < b + c and b < a + c and c < a + b:
        print("Os valores formam um triângulo")
    else:
        print("Os valores NÃO formam um triângulo")

A = float(input("Digite o valor de A: "))
B = float(input("Digite o valor de B: "))
C = float(input("Digite o valor de C: "))

verifica_triangulo(A, B, C)
