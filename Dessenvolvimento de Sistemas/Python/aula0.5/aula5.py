log_bruto = "  ID_2026-SECTOR_A4-TEMP_75C  "
log_limpo = log_bruto.strip()

id_sistema = log_limpo[3:7]
print(f"{id_sistema}")
setor = log_limpo [8:16]
print(f"{setor}")

print("Log em maiusculas: ", log_limpo.upper())
print("Log em minusculas: ", log_limpo.lower())

log_formado = log_limpo.replace("_", " ")
print("Log formatado: ", log_formado)

componentes = log_limpo.split("P")
print("\nlista de componentes: ", componentes)

tem_setor_a = "Sector_a" in log_limpo
print(f"\n0 Log Pertence ao sertor A? {tem_setor_a}")

codigo_secreto = "TX-990"
codigo_invertido = codigo_secreto [::-1]
print(f"Codigo reverso: {codigo_invertido}")
