print ("--- SISTEMAS DE RH v1.0 ---")

nome = input ("Digite o nome completo: ")
idade = int(input("Digite a idade: "))
salario_Atual = float(input("Digite o salário atual: "))
ano_aposentadoria = 2026 +(65 - idade)
novo_salario = salario_Atual * 1.10 

print("\n--- FICHA GERADA ---")
print(f"funcionario: {nome}")
print(f"idade registrada: {idade} anos")
print(f"Ano estimado de reforma: {ano_aposentadoria}")
print(f"Salário projetado: R$ {novo_salario:.2f}")

nome = input("Qual é o seu nome de Aranha: ")
terra = input("De qual terra você é? ")
print (f"Boas vindas Mr {nome}da terra {terra}á sociedade Aranha")