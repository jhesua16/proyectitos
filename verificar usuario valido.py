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
print(cumple)
print(condicion1)
print(condicion2)
print(condicion3)
