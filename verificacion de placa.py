placa = input("ingrese su placa: ").upper()
matricula = float(input("ingrese el valor de su matrícula: "))
letras = placa[0:3]
guion = placa[3]
numeros = placa[4:]
redondeo = round(matricula, 2)
provincia = placa[0]
ultimo_digito = placa[-1]
placa_oculta = letras + guion + "****" + ultimo_digito
print(f'{"placa":<15}{placa:>10}')
print(f'{"provincia":<15}{provincia:>10}')
print(f'{"letras":<15}{letras:>10}')
print(f'{"numeros":<15}{numeros:>10}')
print(f'{"ultimo digito":<15}{ultimo_digito:>10}')
print(f'{"placa oculta":<15}{placa_oculta:>10}')
print(f'{"matricula ($)":<15}{redondeo:>10}')

