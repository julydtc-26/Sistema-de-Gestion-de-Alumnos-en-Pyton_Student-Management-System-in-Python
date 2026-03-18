menu = """
====================SISTEMA DE ESTUDIANTES====================
1. Registrar estudiante
2. Mostrar todos los estudiantes
3. Salir
"""

estudiantes = []
 
def registrar_estudiante():
    nombre = input("Ingrese su nombre: ")

    while True:
        try:
            edad = int(input("Ingrese su edad: ")) 
            if 0 < edad < 120:
                break
            else:
                print("Edad no válida")
        except:
            print("Ingrese un número válido")
    
    notas = []
    for i in range(1,4):
        while True:
            try:
                nota = float(input(f"Ingrese nota {i}: "))
                if 0 <= nota <= 5:
                    notas.append(nota)
                    break
                else:
                    print("La nota debe estar entre 0.0 y 5.0")
            except:
                print("Ingrese un número válido")

    return {
        "nombre": nombre, "edad": edad, "notas": notas
        }


def calcular_promedio(n1, n2, n3):
    return (n1 + n2 + n3) / 3

def evaluar_estado(promedio):
    if promedio >= 4.0:
        return "Aprobado"
    elif promedio >= 3.0:
        return "En recuperación"
    else:
        return "Reprobado"
    
def mostrar_estudiantes():
    if not estudiantes:
        print("No hay estudiantes registrados.")
        return
    
    print("\n===== LISTA DE ESTUDIANTES =====")
    for est in estudiantes:
        print(f"\nNombre: {est['nombre']}")
        print(f"Edad: {est['edad']}")
        print(f"Promedio: {est['promedio']:.2f}")
        print(f"Estado: {est['estado']}")


def salir():
    print("Saliendo del sistema....")
    resumen = len(estudiantes)
    if resumen > 0:
        suma = sum(est["promedio"] for est in estudiantes)
        promedio_general = suma / resumen
    else:
        promedio_general = 0

    print(f"""
====================SISTEMA DE ESTUDIANTES====================
Total de estudiantes registrados: {resumen}
Promedio general del grupo: {promedio_general:.2f}
Programa finalizado
""")


opcion = 0
while opcion != 3:
    print(menu)
    try:
        opcion = int(input("Ingrese una opción del menú: "))
    except:
         print("Opción no válida. Por favor, elige una opción del menú.")
         continue
    
    if opcion == 1:
        estudiante = registrar_estudiante()
        promedio = calcular_promedio(
        estudiante["notas"][0],
        estudiante["notas"][1],
        estudiante["notas"][2]
    )
        estado = (evaluar_estado(promedio))
            
        estudiante["promedio"] = promedio
        estudiante["estado"] = estado

        estudiantes.append(estudiante)

        print(f"\nPromedio: {promedio:.2f}")
        print(f"Estado: {estado}")

    elif opcion == 2:
        mostrar_estudiantes()

    elif opcion == 3:
        salir()

    else:
        print("Opción no válida")   
            
            
   

