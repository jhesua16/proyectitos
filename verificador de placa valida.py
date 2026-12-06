placa = input("ingrese su placa:")
condicion1 = len(placa) == 8
condicion2 = placa[0:3].isalpha()
condicion3 = placa[3] == "-"
condicion4 = placa[-1:-3:-1].isdigit()
cumple = condicion1 and condicion2 and condicion3 and condicion4
print(f'su placa cumple:{cumple}')