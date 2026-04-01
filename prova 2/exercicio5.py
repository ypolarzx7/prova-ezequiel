valor = float(input("Digite o valor do produto: R$ "))
percentual = float(input("Digite o percentual de desconto: % "))

desconto = valor * (percentual / 100)
preco_final = valor - desconto

print(f"Valor do desconto: R$ {desconto:.2f}")
print(f"Preço final: R$ {preco_final:.2f}")