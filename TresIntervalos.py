x = int(input("Ingrese el numero a evaluar: "))

a1 = int(input("Ingrese el limite inferior del primer intervalo: "))
b1 = int(input("Ingrese el limite superior del primer intervalo: "))

a2 = int(input("Ingrese el limite inferior del segundo intervalo: "))
b2 = int(input("Ingrese el limite superior del segundo intervalo: "))

a3 = int(input("Ingrese el limite inferior del tercer intervalo: "))
b3 = int(input("Ingrese el limite superior del tercer intervalo: "))

if (x > a1 and x < b1) or (x > a2 and x < b2) or (x > a3 and x < b3):
    print("El numero", x, "se encuentra en uno de los intervalos.")
else:
    print("El numero", x, "se encuentra fuera de todos los intervalos.")
