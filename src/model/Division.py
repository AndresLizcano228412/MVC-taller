class Division:
    def set_dividendo(self, dividendo):
        self._dividendo = dividendo

    def set_divisor(self, divisor):
        self._divisor = divisor

    def get_dividendo(self):
        return self._dividendo

    def get_divisor(self):
        return self._divisor

    def operar(self):
        return self._dividendo / self._divisor
