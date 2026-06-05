from modelos.pessoa import Pessoa

class Entregador(Pessoa):

    def __init__(self, nome, veiculo, cnh):
        super()._init_(nome)

        self.__veiculo = veiculo
        self.__cnh = cnh

    @property
    def veiculo(self):
        return self.__veiculo

    @property
    def cnh(self):
        return self.__cnh