# # x = 0
# # while x < 3:
# #     x+=1
# #     print() 
# import random
# y = 0
# while y < 20:
#     y+= 1
#     print(f"Bloco {y} colocado!")


# coracao = 20
# while coracao >= 0:
#     coracao -= 3
#     print(f"Vida atual {coracao}")

#     if coracao<= 0:
#         print("\nVocê perdeu")
#         break


# esmeralda = 0
# itens = 100
# while itens > 0:
#     esmeralda+= 1
#     itens += 15
#     print(f"Item {esmeralda} minerado! Energia restante: {itens}")
#     break
# print(f"\nTotal: {esmeralda} itens colecionados !")
import random
tentativa = 0
diamante = 0
blocos = 0
while diamante < 0 :
    tentativa+= 1
    blocos+= 1
    sorteBlocos = random.choice(["pedra", "ferro", "ouro", "diamante"])
    print(f"")
    if sorteBlocos == "diamante":
        diamante = 1
        print(f"Parebens você pegou um diamante")
        break
    elif sorteBlocos == "pedra":
        print(f"Você ganhou uma pedra")
    elif sorteBlocos == "ouro":
        print(f"Você ganhou uma ouro")
    elif sorteBlocos == "ferro":
        print(f"Você ganhou uma ferro")
    else:
        print(f"Acbou suas tentativas")
print(f"{blocos}")


madeira = 0
pedra = 0
vidro = 0
materia= random.randint([madeira, pedra, vidro])
while :
    compra = 



