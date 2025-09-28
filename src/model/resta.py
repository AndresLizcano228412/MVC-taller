class Resta:
    def set_minuendo(self, minuendo):
        self._minuendo = minuendo

    def set_sustraendo(self, sustraendo):
        self._sustraendo = sustraendo

    def get_minuendo(self):
        return self._minuendo

    def get_sustraendo(self):
        return self._sustraendo

    def operar(self):
        return self._minuendo - self._sustraendo
