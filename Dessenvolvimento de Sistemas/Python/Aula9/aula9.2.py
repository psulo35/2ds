print("=== CRAFTING TABLE ===")
continuar = "s" 
while continuar == "s":
    item = input("Oque deseja craftar (s/n)? ")
    print(f"Você craftou: {item}!")
    continuar = input("Deseja craftar outro item? (s/n)")