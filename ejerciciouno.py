#ejercicio 1

#zona de funciones
def tomar_numero():
    numero = int(input("ingrese un numero: "))
    mensaje = calcular_numero(numero)
    imprimir_mensaje(mensaje)

def calcular_numero(dato_numero):
    if dato_numero > 0:
        mensaje = "El numero es positivo."
    elif dato_numero == 0:
        mensaje = "El numero es neutro"
    else:
        mensaje = "El numero es negativo."

    return mensaje

def imprimir_mensaje(dato_mensaje):
    print(dato_mensaje)

#zona de codigo principal

tomar_numero()