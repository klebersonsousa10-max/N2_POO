from modelos.cliente import Cliente

class ClienteService:

    def _init_(self):
        self.__clientes = []

    def cadastrar_cliente(self, nome, cpf, telefone, endereco):
        cliente = Cliente(nome, cpf, telefone, endereco)

        self.__clientes.append(cliente)

        print("Cliente cadastrado com sucesso!")

    def listar_clientes(self):
        for cliente in self.__clientes:
            print(cliente)

    def buscar_cliente(self, cpf):
        for cliente in self.__clientes:
            if cliente.cpf == cpf:
                return cliente

        return None