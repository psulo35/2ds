while True:
    print("\n=== INVENTARIO DE LINK ===")
    print("1. Ver espadas")
    print("2. Ver escudos")
    print("3. Ver poções")
    print("0. Sair")

    opcao = input ("Escolha: ")
  
    print(opcao)
    if opcao == "1":
        print(" Espada do Mestre, Espada Kokiri")
    elif opcao == "2":
        print("Escudo Hyliano, Escudo Deku")
    elif opcao == "3":
        print("Poção Vermelha (HP), Poção Verde (MP)")
    elif opcao == "0":
        print("Inventario fechado!")
        break
    else:
        print("Opção Invalida! Tente novamente.")
        