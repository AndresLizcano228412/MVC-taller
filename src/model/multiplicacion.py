class Multiplicacion:
    def set_multiplicando(self, multiplicando):
        self._multiplicando = multiplicando

    def set_multiplicador(self, multiplicador):
        self._multiplicador = multiplicador

    def get_multiplicando(self):
        return self._multiplicando

    def get_multiplicador(self):
        return self._multiplicador

    def operar(self):
        return self._multiplicando * self._multiplicador
