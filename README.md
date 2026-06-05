# N2_POO
Primeira avaliação N2 programação Orientado a Objetos


Fast Delivery Express 🚚

Descrição do Projeto

O Fast Delivery Express é um sistema de gerenciamento de entregas urbanas desenvolvido em Python utilizando os principais conceitos da Programação Orientada a Objetos (POO).

O sistema permite cadastrar clientes, criar pedidos, calcular fretes de diferentes tipos de entrega e atualizar o status dos pedidos.

---

Funcionalidades

- Cadastro de clientes
- Listagem de clientes
- Criação de pedidos
- Cálculo automático de frete
- Atualização de status dos pedidos
- Listagem de pedidos cadastrados

---

Estrutura do Projeto

N2_POO/
│
├── main.py
│
├── modelos/
│   ├── pessoa.py
│   ├── cliente.py
│   ├── entregador.py
│   ├── entrega.py
│   └── pedido.py
│
├── interfaces/
│   └── calculo_frete_interface.py
│
├── services/
│   ├── cliente_service.py
│   ├── pedido_service.py
│   └── entrega_service.py
│
├── util/
│   ├── menu.py
│   ├── validacoes.py
│   └── formatador.py
│
└── README.md

---

Explicação dos Arquivos

main.py

Arquivo principal do sistema.

Responsável por:

- Exibir o menu de opções.
- Receber dados digitados pelo usuário.
- Chamar os serviços responsáveis pelas operações.

---

modelos/pessoa.py

Classe base do sistema.

Armazena o atributo:

- Nome

Utiliza encapsulamento através de atributos privados e propriedades.

---

modelos/cliente.py

Classe que representa um cliente.

Herda da classe Pessoa.

Atributos:

- CPF
- Telefone
- Endereço

---

modelos/entregador.py

Classe que representa um entregador.

Herda da classe Pessoa.

Atributos:

- Veículo
- CNH

---

modelos/entrega.py

Contém as classes responsáveis pelo cálculo do frete.

EntregaComum

Frete calculado por:

distancia * 1.5

EntregaExpressa

Frete calculado por:

distancia * 3

EntregaPremium

Frete calculado por:

(distancia * 5) + 20

Cada classe implementa o método:

calcular_frete()

---

modelos/pedido.py

Representa um pedido realizado por um cliente.

Atributos:

- Código
- Cliente
- Peso
- Distância
- Tipo de entrega
- Status

Também possui o método:

calcular_frete()

que utiliza polimorfismo para calcular o valor conforme o tipo de entrega escolhido.

---

interfaces/calculo_frete_interface.py

Interface abstrata utilizada pelas classes de entrega.

Define o método obrigatório:

calcular_frete()

Garantindo que todos os tipos de entrega possuam a mesma estrutura.

---

services/cliente_service.py

Responsável pelas regras de negócio relacionadas aos clientes.

Funções:

- cadastrar_cliente()
- listar_clientes()
- buscar_cliente()

---

services/pedido_service.py

Responsável pelo gerenciamento dos pedidos.

Funções:

- criar_pedido()
- listar_pedidos()
- atualizar_status()

---

services/entrega_service.py

Responsável pelo cálculo do frete.

Função:

calcular()

---

util/menu.py

Exibe o menu principal do sistema.

---

util/validacoes.py

Contém funções auxiliares para validação de dados.

---

util/formatador.py

Contém funções para formatação de valores monetários.

---

Conceitos de Programação Orientada a Objetos Utilizados

Encapsulamento

Os atributos são privados e acessados através de propriedades.

Exemplo:

self.__cpf

---

Herança

As classes Cliente e Entregador herdam da classe Pessoa.

class Cliente(Pessoa):

---

Polimorfismo

Cada tipo de entrega possui uma implementação diferente para calcular o frete.

EntregaComum
EntregaExpressa
EntregaPremium

---

Abstração

A interface CalculoFreteInterface define um contrato para todas as classes de entrega.

---

Como Executar

No terminal execute:

python main.py

---

Exemplo de Uso

Cadastro de Cliente

Nome: João
CPF: 12345678900
Telefone: 88999999999
Endereço: Rua A

Criação de Pedido

Código do pedido: 001
CPF do cliente: 12345678900
Peso: 10
Distância: 15
Tipo: Expressa

---

Tecnologias Utilizadas

- Python 3
- Git
- GitHub
- GitHub Codespaces

---

Autor

Wellington sKleberson Sousa

Projeto desenvolvido para a disciplina de Programação Orientada a Objetos.