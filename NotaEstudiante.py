nota1 = float(input("Ingrese la nota 1: "))
nota2 = float(input("Ingrese la nota 2: "))
nota3 = float(input("Ingrese la nota 3: "))
nota4 = float(input("Ingrese la nota 4: "))
nota5 = float(input("Ingrese la nota 5: "))

notaDefinitiva = (nota1 + nota2 + nota3 + nota4 + nota5) / 5

if (nota1 >= 0.0 and nota1 <= 5.0) and (nota2 >= 0.0 and nota2 <= 5.0) and (nota3 >= 0.0 and nota3 <= 5.0) and (nota4 >= 0.0 and nota4 <= 5.0) and (nota5 >= 0.0 and nota5 <= 5.0):

    if notaDefinitiva > 3.5:
        print("El estudiante paso el curso")

    else:
        print("El estudiante perdio el curso")

else:
    print("Una o mas notas estan fuera del rango permitido (0.0 a 5.0)")
