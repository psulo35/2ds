# cargo = input("Cargo (Admin/User/Guest): ").capitalize()
# tentativas = int(input("Tentativas de login hoje: "))
# sistema_ativo = True

# if cargo == "Admin" and tentativas <5:
#     print("\n[ACESSO TOTAL CONCEDIDO]")
# elif cargo == "User" or cargo == "Admin":
#     print("\n[ACESSO RESTRITO CONCEDIDO]")
# else:
#     print("\n[ACESSO NEGADO]")

# print("\n--- CONFIGURAÇÕES DE PERFIL ---")
# match cargo:
#     case "Admin":
#         print("Painel: Editar, Apagar, Criar.")
#     case "User":
#         print("Painel: Visualizar, Editar Próprio.")
#     case _:
#         print("Cargo não indentificado no sistema.")
    
# lanterna = input("Tens lanterna(sim ou não)?: ")
# coragem = input("Tens coragem(sim ou não)?: ")

# if lanterna == "sim" and coragem == "sim":
#     print("Acesso ao mundo invertido concedido")
# else:
#     print("Você não pode entrar no mundo invertido!!!")


# nome_personagem = input("Qual é o nome do seu personagem(Eleven/Dustin/Steve)?: ").capitalize()

# match nome_personagem:
#     case"Eleven":
#         print("Poderes pisquicos")
#     case"Dustin":
#         print("Especialista em Rádios")
#     case"Steve":
#         print("O babá")


# nivel_cansaco =int(input("Qual é o seu nivel de cansaço de 0 a 100?: "))
# nivel_fome = input("Você esta com fome (True or false) ?: ") == True
 
# if nivel_cansaco > 80 or nivel_fome :
#     print("Poderes Desativados")


# canal_percorrido = input("Qual canal você pretende percorrer(Canal 1, Canal 2, Outro Canal)").capitalize()
# match canal_percorrido:
#     case "Canal 1":
#         print("Sintonizado na Russia")
#     case "Canal 2":
#         print("Sintonizado no Shopping")
#     case "Outro Canal":
#         print("Apenas ruido...")



arma = bool(input("Você tem arma?: ")) == "True"
municao = bool(input("Você tem muniçao?:")) == "True"
distancia_casa = bool(input("Você esta perto ou longe de casa?: "))== "True"

if (arma and municao)  or (distancia_casa) :
    print("Hopper Sobrevive")
else:
    print("Hopper morreu.")


musica_favorita = input("Qual é a sua musica favorita?: ")
walkman = bool(input("O walkman esta ligado?: ")) == "True"
max_transe = bool(input("A Max esta em Transe?: ")) == "True"

if (walkman and max_transe) and musica_favorita == "Running Up That Hill":
    print("Ela escapou do vecna!")
elif walkman == False and max_transe:
    print("Corra, Lucas! Ligue o radio!")
else:
    print("Tudo calmo em Hawkings por enquanto")
