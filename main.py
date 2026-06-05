from services.cliente_service import ClienteService
from services.pedido_service import PedidoService
from modelos.entrega import EntregaComum, EntregaExpressa, EntregaPremium
from util.menu import exibir_menu

cliente_service = ClienteService()
pedido_service = PedidoService()

while True:
    exibir_menu()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        cpf = input("CPF: ")
        telefone = input("Telefone: ")
        endereco = input("Endereço: ")

        cliente_service.cadastrar_cliente(nome, cpf, telefone, endereco)

    elif opcao == "2":
        cliente_service.listar_clientes()

    elif opcao == "3":
        codigo = input("Código do pedido: ")
        cpf = input("CPF do cliente: ")

        cliente = cliente_service.buscar_cliente(cpf)
 
        if cliente:
            peso = float(input("Peso: "))
            distancia = float(input("Distância: "))

            print("1 - Entrega Comum")
            print("2 - Entrega Expressa")
            print("3 - Entrega Premium")

            tipo = input("Tipo de entrega: ")

            if tipo == "1":
                entrega = EntregaComum(distancia)
            elif tipo == "2":
                entrega = EntregaExpressa(distancia)
            else:
                entrega = EntregaPremium(distancia)

            pedido_service.criar_pedido(
                codigo,
                cliente,
                peso,
                distancia,
                entrega
            )

        else:
            print("Cliente não encontrado!")

    elif opcao == "4":
        pedido_service.listar_pedidos()

    elif opcao == "5":
        codigo = input("Código do pedido: ")
        status = input("Novo status: ")

        pedido_service.atualizar_status(codigo, status)

    elif opcao == "0":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida!")