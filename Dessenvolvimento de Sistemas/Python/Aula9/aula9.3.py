import random
vida = 100
passos = 0

while vida > 0:
    passos += 1
    encontro = random.choice(["nada", "nada", "diamante", "creeper"])

    if encontro =="creeper":
        print(f"Passo {passos}: CREEPER! Fugindo")
        break
    elif encontro == "diamante":
        print(f"Passo {passos}: Nada por aqui...")

print(f"Exploração encerrada após {passos} passos.")

itens = ["madeira", "pedra", "lixo", "ferro", "lixo", "diamante"]
indice = 0

while indice<len(itens):
    item = itens[indice]
    indice += 1

    if item == "lixo":
        continue

    print(f"Item coletado: {item}")

