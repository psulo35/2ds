produto = int(input("Quanto vale seu produto?: "))
percen_desc = int(input("Qual é o seu percentual de desconto?: "))
valor_desconto = produto / 100 * percen_desc
valor_final = produto - valor_desconto
print("\n" + "-" * 15 + "Produtos com desconto do mercado" + "-" * 15)
print(f"\nVocê tera: {valor_desconto:.2f} reais de desconto")
print(f"Você pagara: {valor_final:.2f} reais nesse produto com desconto ")
print("\n" + "-" * 15 + "             FIM            " + "-" * 15)