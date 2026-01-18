import math

def calcular_tinta(area):
    litros = area / 3
    latas = math.ceil(litros / 18)
    preco = latas * 80
    return latas, preco

area = float(input("Digite a área a ser pintada (em m²): "))

latas, preco_total = calcular_tinta(area)

print(f"Quantidade de latas: {latas}")
print(f"Preço total: R$ {preco_total:.2f}")
