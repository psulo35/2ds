capacidade = float(input("Qual é a capacidade do cartucho (ml): "))
gastos_balancada = float(input("Gasto por balança (ml): "))
soma_aranha = capacidade / gastos_balancada

print(f"O aranha pode balançar {soma_aranha:.2f} antes de acabar a teia.")