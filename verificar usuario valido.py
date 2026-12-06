import random as rd
usuario = input("ingrese su usuario:")
condicion1 = len(usuario) >= 8
condicion2 = usuario.islower()
lista = ["1", "3"]
condicion3 = False
for letra in usuario:
    if letra in lista:
        condicion3 = True
        break
cumple = condicion1 and condicion2 and condicion3
usuario_oculto =""
for posicion in range(len(usuario)):
    if posicion < 2:
        usuario_oculto += usuario[posicion]
    else:
        usuario_oculto += "*"
cuadernos = rd.randint(10, 50)
cuadernos_c = cuadernos//5
cuadernos_s = cuadernos % 5
precio_p = float(input("ingrese el precio por de cuadernos por paquete:"))
subtotal = (precio_p * cuadernos_c) + (1.5 * cuadernos_s)
print(f'{"usuario:":>20}{usuario:<30}')
print(f'{"usuario cumple:?":>20}{cumple:<30}')
print(f'{"codigo:":>20}{usuario_oculto:<30}')
print(f'{"total paquetes:":>20}{cuadernos_c:0>30}{"sueltos:":>40}{cuadernos_s:<50}')