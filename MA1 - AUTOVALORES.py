import numpy as np

def clasificar_forma_cuadratica(autovalores): #funcion. Toma array de autov. para determinar la naturaleza de la forma cuadratica asociada
    autovalores_r = np.around(autovalores, 6) #Para redondear a 6 decimales
    
    positivos = np.sum(autovalores_r > 1e-6)  #resolución -> problema de impreciÓn flotante (IEEE 754)
                                              #Asegura que valores claramente mayores a 0 se cuenten como positivos.
                                            
    negativos = np.sum(autovalores_r < -1e-6) #Asegura que valores claramente menores a 0 se cuenten como negativos.
    ceros = len(autovalores) - positivos - negativos #Calcula numero de autovalores que son esencialmente 0
    n = len(autovalores) #len() determina cant. elementos en colección

    if positivos == n: #toda esta sección (L.13 - L.25) sirve para tener un criterio de autovalor utilizando los contadores (+/-/0)
        return "DEFINIDA POSITIVA (todos lambda > 0)"  
    elif negativos == n:
        return "DEFINIDA NEGATIVA (todos lambda < 0)" 
    elif positivos > 0 and negativos > 0:
        return "INDEFINIDA (lambda positivos y negativos)" 
    elif positivos > 0 and negativos == 0 and ceros > 0:
        return "SEMIDEFEINIDA POSITIVA (lambda 0, con al menos un lambda = 0)"
    elif negativos > 0 and positivos == 0 and ceros > 0:
        return "SEMIDEFINIDA NEGATIVA (lambda 0, con al menos un lambda = 0)"
    else:
        return "Clasificación No Concluyente"

def calculadora_autovalores(): #F. Principal encargada de ejecutar el flujo de datos, calculo y output.
    print("")
    print("") #Estos son printeos innecesarios que sirven para visualizar el code de forma mas prolija.
    print("-------------------------------------------------------------------------------")
    print(" CALCULADORA DE AUTOVALORES | MATEMÁTICA APLICADA I - CAT. VENTURINI - GRUPO 1 ")
    print("-------------------------------------------------------------------------------")
    print("")
    
    try: #(L.34-L.41) Manejo de errores por "Invalid inputs" (Ej. Input = x<=0) En este codigo
        n = int(input("  >> Introduce la dimensión N de la matriz (N x N): "))
        if n <= 0:
            print("\nError: La dimensión debe ser positiva.")
            return
    except ValueError:
        print("\nError: Entrada no válida para la dimensión.")
        return

    matriz = [] #Lista vacia que sirve como "contenedor temporal" para guardar filas mientras el user las introduce.
    print("\n  >> Ingresa los elementos de la matriz simétrica, fila por fila:")
    for i in range(n): #Itera "while true" hasta que el input sea valido, asegurando que se introduzcan solo numeros "correctos"
        while True:
            try:
                fila_str = input(f"Fila {i + 1} (separa con espacios): ")
                fila = [float(x) for x in fila_str.split()]
                
                if len(fila) == n:
                    matriz.append(fila)
                    break
                else:
                    print(f"     Error: La fila debe tener {n} elementos. Intenta de nuevo.")
            except ValueError:
                print("     Error: Asegúrate de introducir solo números válidos.")

    A = np.array(matriz) #convierte lista en matriz
    print("")
    print("\n-------------------------------------------------------------------")
    print("MATRIZ A INTRODUCIDA:\n", A) #reminder visual
    print("-------------------------------------------------------------------")
    print("")

    try:
        autovalores, autovectores = np.linalg.eig(A) 

        print("RESULTADOS DEL CÁLCULO:")
        print("Autovalores (lambda) =", np.around(autovalores, 4))
        
        clasificacion = clasificar_forma_cuadratica(autovalores) #Se utiliza función creada anteriormente
        print(f"\nClasificación de la Forma Cuadrática: {clasificacion}")
        
        print("\nAutovectores (V):\n", np.around(autovectores, 4))
        print("")
        print("-------------------------------------------------------------------")

    except np.linalg.LinAlgError as e: #Por si el calculo de autoval. falla
        print(f"\nERROR DE CÁLCULO: {e}")
        print("Asegúrate de que la matriz sea válida.")
        print("-------------------------------------------------------------------")

if __name__ == "__main__":
    calculadora_autovalores()