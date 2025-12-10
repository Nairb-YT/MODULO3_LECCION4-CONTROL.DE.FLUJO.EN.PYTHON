"""
Ejercicio1: Uso Basico de while
imprime los numeros del 1 al 5 usando un ciclo while
"""
numero = 1
while numero <=5:
    print(numero)
    numero += 1

"""
Ejercicio 2: Uso basico de for
Recorre una lista de frutas y las imprime
"""
frutas = ["manzana", "platanos", "naranja"]
for frutas in frutas:
    print(frutas)

"""
Ejercicio 3: Condiones en un ciclo y recorrer los numero del 1 al 10
si es par -> imprime "par" si es impar -> imprimer "impar"
"""
for numero in range(1, 11):
    if numero % 2 == 0:
        print(numero, "par")
    else:
        print(numero, "impar")


"""
Ejercicio 4: Ciclos infinitos controlado con break y solicitar numeros al usuario hasta que
ingrese 0 cuando sale 0 sale break
"""
while True:
    numero = int(input("Ingresa 0 para salir: "))
    if numero == 0:
        print("Fin del ciclo")
        break
    print("Ingresaste:", numero)

"""
Ejercicio 5: Ciclos anidados
Imprimir tabla de multiplicar de 1 a 3
"""
for i in range(1, 4):
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)

"""
Ejercicio 6: Uso d Continue
Recorrer una lista de nombres si el nombre, si el nombre es juan lo omite el continue
"""
nombres = ["pedro", "juan", "ana", "luis"]
for nombre in nombres:
    if nombre == "juan":
        continue
    print(nombre)