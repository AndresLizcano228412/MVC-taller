from model.Suma import Suma
from model.Resta import Resta
from model.Multiplicacion import Multiplicacion
from model.Division import Division
from model.Residuo import Residuo


def ejecutar(opcion, a, b):
    if opcion == 1:
        operacion = Suma()
        operacion.set_sumando1(a)
        operacion.set_sumando2(b)
        return operacion.operar()
    elif opcion == 2:
        operacion = Resta()
        operacion.set_minuendo(a)
        operacion.set_sustraendo(b)
        return operacion.operar()
    elif opcion == 3:
        operacion = Multiplicacion()
        operacion.set_multiplicando(a)
        operacion.set_multiplicador(b)
        return operacion.operar()
    elif opcion == 4:
        operacion = Division()
        operacion.set_dividendo(a)
        operacion.set_divisor(b)
        return operacion.operar()
    elif opcion == 5:
        operacion = Residuo()
        operacion.set_dividendo(a)
        operacion.set_divisor(b)
        return operacion.operar()
    else:
        return "opcioninvalida"
