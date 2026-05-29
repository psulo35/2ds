print("--- CADATRO MIGUEL OHARA ---")
nome_heroi = input("Qual o nome do herois? ")
print(f"{nome_heroi}")
idade = int(input("Qual é a sua idade? :"))
print(f"{idade}")
num_capiturados = int(input("Quantos vilões você capturou?: "))
print(f"{num_capiturados}")
calculo_final = num_capiturados * idade 
print(f"{calculo_final}")

input(f"Historico do heroi é {calculo_final:.2f} ")
print ("--- SUA FICHA ESTÁ GERADA, SEU SCORE ESTÁ CALCULADO ---")