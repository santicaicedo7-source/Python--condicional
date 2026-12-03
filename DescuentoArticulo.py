costo = float(input("Ingrese el valor del articulo: "))

if costo > 150000:
    descuento = costo * 0.05
    print("El valor del descuento es", descuento)
else:
    print("Su articulo no tiene descuento:")