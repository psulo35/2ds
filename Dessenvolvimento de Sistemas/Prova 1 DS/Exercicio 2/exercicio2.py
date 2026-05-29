nome = str(input("Qual é o seu nome?: "))
idade = int(input("Qual é a sua idade?: "))
aluno_ativo = bool(input("Você estuda?: ")) == True

print("\n" + "-" * 15 + " Informações Aluno " + "-" * 15)
print("\nSeu nome é:",nome)
print("\nSua idade é:",idade)
print("\nVocê estuda:",aluno_ativo)
print("\n" + "-" * 15 + " TIPO DA VARIAVEL " + "-" * 15)
print("\n",type(nome))
print("\n",type(idade))
print("\n",type(aluno_ativo))
print("\n" + "-" * 16 + "       FIM       " + "-" * 16)

