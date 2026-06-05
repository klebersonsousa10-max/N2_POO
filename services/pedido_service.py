from modelos.pedido import Pedido

class PedidoService:

    def _init_(self):
        self.__pedidos = []

    def criar_pedido(self, codigo, cliente, peso, distancia, entrega):
        pedido = Pedido(
            codigo,
            cliente,
            peso,
            distancia,
            entrega
        )

        self.__pedidos.append(pedido)

        print("Pedido criado com sucesso!")

    def listar_pedidos(self):
        for pedido in self.__pedidos:
            print(pedido)

    def atualizar_status(self, codigo, novo_status):
        for pedido in self.__pedidos:
            if pedido.codigo == codigo:
                pedido.status = novo_status
                print("Status atualizado!")
                return

        print("Pedido não encontrado!")