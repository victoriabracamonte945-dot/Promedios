def principal():
    saludo()
    CantAlum, CantPar = Cantidades()
    notas, alumno = Notas (CantAlum, CantPar)
    Calcpromedio (CantAlum, CantPar, notas, alumno)
    print("")
    despedida()

def saludo():
    print("BIENVENIDOS")
    print("Calcularemos su promedio según sus notas :)")
    print("")

def Cantidades():
    CantAlum = int(input("Ingrese la cantidad de alumnos: "))
    CantPar = int(input("Ingrese la cantidad de parciales: "))
    return CantAlum, CantPar

def Notas(CantAlum, CantPar):
    notas = []
    alumno = []
    for i in range(CantAlum):
        print("")
        print("ALUMNOS")
        (print("Ingrese el nombre del alumno", i+1, ": "))
        alumno.append(input(""))
        print("")
        print("NOTAS")
        for i in range(CantPar):
            (print("Ingrese la nota del parcial", i+1, ": "))
            Nt = int(input(""))
            notas.append(Nt)
            if  0 <= Nt <=10:
                continue
            else:
                print("ERROR. Se ingresaron notas inválidas")
                input("Presione enter para salir...")
                exit()
    return notas, alumno

def Calcpromedio(CantAlum, CantPar, notas, alumno):
    for i in range(CantAlum):
        suma = 0

        for j in range(CantPar):
            suma = suma + notas[i*CantPar + j]

        promedio = suma / CantPar

        print("El promedio de", alumno[i], "es:", promedio)

def despedida():
    print("Muchas gracias por probar el programa :)")
    input("Presione enter para salir...")

principal()