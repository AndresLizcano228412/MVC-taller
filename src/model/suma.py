class Suma:
    def set_sumando1(self, sumando1):
        self._sumando1 = sumando1

    def set_sumando2(self, sumando2):
        self._sumando2 = sumando2

    def get_sumando1(self):
        return self._sumando1

    def get_sumando2(self):
        return self._sumando2

    def operar(self):
        return self._sumando1 + self._sumando2
