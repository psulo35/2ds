personagens = ["Mario", "Luigi", "Peach", "Toad", "Yoshi"]

for personagem in personagens:
    print(f"{personagem} entro na fase!")

print("---------------------")
itens = ["Cogumelo", "Estrela", "Flor de fogo", "Pena"]

for indice, item in enumerate(itens):
    print(f"Slot {indice}: {item}")
print("---------------------")

nome = "Mario"
for indice, item in enumerate(nome):
    print(f"Slot {indice} Letra: {item}")
print("---------------------")

frase = "Super Mario Bros"
vogais = "aeiouAEIOU"
contador = 0

for letra in frase:

    if letra in vogais:
        contador += 1

print(f"Total de vogais: {contador}")
print("---------------------")

mundos =  ["Mundo 1", "Mundo 2", "Mundo 3"]
fases = ["fase 1", "fase 2", "fase 3", "fase 4"]

for mundo in mundos:
    print(f"\n  ==== {mundo} ====")
    for fase in fases:
        print(f"{mundo}   -   {fase}")
print("---------------------")
 
jogadores = [
    {"nome": "Mario", "moedas": 150},
    {"nome": "luigi", "moedas": 120},
    {"nome": "Peach", "moedas": 200},
    {"nome": "Toad", "moedas":80}
]

print("=== RANKING DE MOEDAS ===")
for posicao, jogador in enumerate(jogadores, start=1):
    print(f"{posicao}º lugar: {jogador['nome']} - {jogador['moedas']} moedas")


for i in range(3):
    for j in range(4):
        print(i,j)