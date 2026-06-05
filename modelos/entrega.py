from interfaces.calculo_frete_interface import CalculoFreteInterface

class EntregaComum(CalculoFreteInterface):

    def __init__(self, distancia):
        self.__distancia = distancia

    def calcular_frete(self):
        return self.__distancia * 1.5


class EntregaExpressa(CalculoFreteInterface):

    def __init__(self, distancia):
        self.__distancia = distancia

    def calcular_frete(self):
        return self.__distancia * 3


class EntregaPremium(CalculoFreteInterface):

    def _init_(self, distancia):
        self.__distancia = distancia

    def calcular_frete(self):
        return (self.__distancia * 5) + 20