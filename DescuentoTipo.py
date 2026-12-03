
precio = float(input("Ingrese el precio del articulo: "))

print("Seleccione el tipo de articulo:")
print("1) Textil")
print("2) Electrodomestico")
print("3) Elementos de cocina")
print("4) Video juego")

tipo = int(input("Ingrese el tipo: "))

if tipo == 1:
    descuento = precio * 0.0
    print("El valor del descuento es:", descuento)

elif tipo == 2:
    descuento = precio * 0.037
    print("El valor del descuento es:", descuento)

elif tipo == 3:
    descuento = precio * 0.042
    print("El valor del descuento es:", descuento)

elif tipo == 4:
    descuento = precio * 0.078
    print("El valor del descuento es:", descuento)

else:
    print("Tipo de articulo no valido.")
