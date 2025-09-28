from controller.controlador import ejecutar
print("Calculadora")
print("1. Suma")
print("2. Resta")
print("3. Multiplicacion")
print("4. Divicion")
print("5. Residuo")
opcion = int(input("elija la operacion: "))
a = int(input("ingrese el 1 numero: "))
b = int(input("ingrese el 2 numero: "))
resultado = ejecutar(opcion, a, b)
print("el resultado es:", resultado)

#  error al iniciar se tiene que usar esto en la terminal python -m view.vista

# NO SABEMOS PORQUE NO DEJA INIAR LA CALCULADORA

# falta mejorar el sistrema de la calculadora con while paraque se repita

# Y NO HAPETE OTRA COSA QUE NO SEA NUMEROS
