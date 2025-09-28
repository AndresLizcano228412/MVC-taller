from controller.controlador import ejecutar
print("Calculadora")
print("1. Suma")
print("2. Resta")
print("3. Multiplicacion")
print("4. Divicion")
print("5. Residuo")
opcion = int(input("elija la operacion: "))
a = float(input("ingrese el 1 numero: "))
b = float(input("ingrese el 2 numero: "))
resultado = ejecutar(opcion, a, b)
print("el resultado es:", resultado)

# error al inicia se tiene que poner el cd src en la terminal y tambien

#  se tiene que usar esto en la terminal python -m view.vista

# NO SABEMOS PORQUE NO DEJA INIAR LA CALCULADORA

# falta mejorar el sistrema de la calculadora con while paraque se repita

# Y NO HACEPTE OTRA COSA QUE NO SEA NUMEROS
