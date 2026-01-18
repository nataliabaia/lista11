A = float(input("Digite o valor de A: "))
B = float(input("Digite o valor de B: "))
C = float(input("Digite o valor de C: "))

if A < B + C and B < A + C and C < A + B:
    print("Os valores formam um triângulo")
else:
    print("Os valores NÃO formam um triângulo")
