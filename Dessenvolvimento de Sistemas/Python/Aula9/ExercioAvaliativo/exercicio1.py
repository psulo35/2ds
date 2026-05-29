# programa começa sorteando um numero de 0 a 100
# ele abre uma pergunta para  o usuario , ola usuario vamos brincar de adivinhar
# pense em um numero de 0 a 100
# eu pensei em um
# qual voce acha que é
# se ele errar da dica se for maior ou menor o numero sorteado

import random
num = random.randint(0,100)
pergunta = input("Olá Usuario vamos brincar de adivinhar? Entao pense em uma numero de 0 a 100?: ")

while True:
    if num > pergunta:
        print(f"O numero é maior que {pergunta}") 
    elif num < pergunta:
        print(f"O numero é menor que {pergunta}")
    else:
        print(f"Acertouuuu!")


