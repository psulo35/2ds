nome_piloto = "Tony Stark"
codinome = "Iron Man"
filiacao = "Vingadores"

versao_armadura = 85
musicao_repulsor = 500

nivel_bateria = 98.5 
consumo_por_minuto = 2.5

sistemas_online = True
ameaca_detectada = False
print ("--- INICIANDO J.A.R.V.I.S ---")
print("Bem-Vindo,", nome_piloto)
print("Armadura Ativa: Mark", versao_armadura)

print("\n[DIAGNOSTICO DE MÉMORIA]")
print("Variável 'bateria' é do tipo:", type(nivel_bateria))
print("Variavel 'online' é do tipo:", type(sistemas_online))

tempo_voo_restante = nivel_bateria / consumo_por_minuto

print("\n[ESTIMATIVA TÁTICA]")
print("Tempo de voo disponivel:", tempo_voo_restante, "minutos")

print("\n>>> ALERTA: DISPARANDO UNI-BEAM <<<")

nivel_bateria = nivel_bateria - 15.5
musicao_repulsor = musicao_repulsor - 50 
print("Status de Pós-combate:")
print("Bateria:", nivel_bateria, "%")
print("Munição:", musicao_repulsor, "unidades")