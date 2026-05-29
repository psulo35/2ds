produto = "Notbook"
preco_unitario = 4500.00
quantidade = 3 

total_bruto = preco_unitario * quantidade

porcent_desco = total_bruto * 0.15
com_desconto = total_bruto - porcent_desco

print("O preço final com desconto ficou: ", com_desconto)

print("--- NOTA FISCAL ---")
print("Produto:", produto)
print("Total Bruto: R$", total_bruto)
print("Desconto Aplicado: R$", porcent_desco)
print("Total a Pagar: R$", com_desconto)

parcelas = 12
valor_parcela = total_bruto / parcelas

print("\n--- OPÇÃO PARCELADA ---")
print("12X de R$", valor_parcela)

vendas_seg = 1200
vendas_ter = 3400
vendas_qua = 5000
media_vendas = (vendas_seg + vendas_ter + vendas_qua) / 3

print("\nMédia de vendas (3dias): R$", media_vendas)

recompensa_usopp = 500
recompensa_freanky = 394
total_reco = recompensa_usopp + recompensa_freanky

print ("A soma dos dois é:", total_reco, "Milhões")
 
forca_base = 5000
forca_atual = forca_base * 2

print("A força atual de luffy é :", forca_atual)

zoro_saque = 100
igual_saque = zoro_saque // 2

print("Zoro dividi igualmente cada um ficou com:", igual_saque )

inimi_um = 80
inimi_dois = 90
inimi_tres = 75
media_forca = (inimi_um + inimi_dois + inimi_tres) //3

print("A média de força dos inimigos é:", media_forca)

tempo_viagem = 4850
tempo_horas = (tempo_viagem // 60)

print("A viagem durou:", tempo_horas,"Horas")