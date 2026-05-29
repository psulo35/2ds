# print("=== ANÁLISE DE RISCO v2.0 ===")

# salario = float(input("Informe o salário mensal: R$ "))
# idade = int(input("Informe a idade: "))
# score_serasa = int(input("Informe o Score de crédito (0-1000): "))

# if salario < 1500:
#     print("\nSTATUS: REPROVADO")
#     print("Motivo: Renda mínima insuficiente.")

# elif score_serasa < 300:
#     print("\nSTATUS: EM ANÁLISE HUMANA")
#     print("Motivo: Histórico de crédito baixo.")

# elif idade < 18:
#     print("\nSTATUS: REPROVADO")
#     print("Motivo: Cliente menor de idade.")

# else:
#     print("\nSTATUS: APROVADO COM SUCESSO!")
#     limite = salario * 0.3
#     print(f"Seu limite inicial será de R$ {limite:.2f}")

# print("\nObrigado por utilizar o nosso sistema.")


caracteristica_principal = (input("Digite a sua caracteristica principal(Coragem, ambição ou inteligência)"))

if caracteristica_principal == "Coragem":
    print("\nGrifinória")

elif caracteristica_principal == "ambição":
    print("\nSonserina")

elif caracteristica_principal == "inteligência":
    print("\nCorvinal")




sua_idade = input("Qual é a sua idade? ")

if sua_idade > 11:
    print("Bem-vindo a Hogwarts!")

else:
    print("Aguarde pela sua carta no próximo ano")


prof_acompanhado = (input("Você esta acompanhado de algum professor(sim ou não)? "))
if prof_acompanhado == ("não"):
    print("Acesso proibido á floresta!")
else:
    print("Você pode entrar na floresta")


nivel_concentração = int(input("Qual é o seu nivel de concentração (0-100)"))
 
if nivel_concentração > 80:
    print("Expelliarmus Perfeito!")

elif nivel_concentração < 50 and 80:
    print("Feitiço fraco, tente novamente")

elif nivel_concentração < 50:
    print("a varinha falhou!")


cor_poção = input("Qual é a cor da sua poção? ")
if cor_poção == "Verde":
    print("Cura Completa")
elif cor_poção == "Azul":
    print("Poção de Invisibilidade")
elif cor_poção == "Vermelho":
    print("Poção Explosiva")
else:
    print("Mistura Desconhecida")
    

tempo_prova = int(input("Em quanto tempo você fez a prova(em segundos)? "))
criaturas_derrotadas = input("Quantas criaturas você ja derrotou")
if tempo_prova == 300 and criaturas_derrotadas > 5:
    print("Você ganhou o trofeu de Ouro")

elif tempo_prova == 300 or criaturas_derrotadas > 5:
    print("Você ganhou Trofeu prata")

else:
    print("Certificado de Participação")
