class Pedido:

    def __init__(self, codigo, cliente, peso, distancia, entrega):
        self.__codigo = codigo
        self.__cliente = cliente
        self.__peso = peso
        self.__distancia = distancia
        self.__entrega = entrega
        self.__status = "Em preparação"

    @property
    def codigo(self):
        return self.__codigo

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, novo_status):
        self.__status = novo_status

    def calcular_frete(self):
        return self.__entrega.calcular_frete()

    def _str_(self):
        return (
            f"Código: {self.__codigo} | "
            f"Cliente: {self.__cliente.nome} | "
            f"Frete: R${self.calcular_frete():.2f} | "
            f"Status: {self.__status}"
        )