minimoValor = int(input("Ingrese el valor minimo del intervalo: "))

maximoValor = int(input("Ingrese el valor maximo del intervalo: "))

x = int(input("Ingrese el numero a evaluar: "))

if x >= minimoValor and x <= maximoValor:
    print("El numero", x, "se encuentra en el intervalo.")

else:
    print("El numero", x, "no se encuentra dentro del intervalo.")
