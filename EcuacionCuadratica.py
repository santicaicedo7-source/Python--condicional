a = float(input("Ingrese el valor de a: "))
b = float(input("Ingrese el valor de b: "))
c = float(input("Ingrese el valor de c: "))

if a != 0:

    discriminante = (b ** 2) - (4 * a * c)

    if discriminante >= 0:
        print("La ecuacion cuadratica si tiene solucion")

    else:
        print("La ecuacion cuadratica no tiene solucion")

else:
    print("El valor de a debe ser diferente de cero para ser una ecuacion cuadratica.")
