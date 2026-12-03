# Ficha 10 - Ex 7
# Base de dados de clientes:
#   clientes = {NIF: {'nome': ..., 'morada': ..., 'telefone': ..., 'email': ...,
#                     'faturas': {numero_fatura: valor, ...}}}
# Menu: 1-Inserir cliente; 2-Eliminar cliente; 3-Listar cliente; 4-Listar todos;
#       5-Inserir fatura; 6-Eliminar fatura; 7-Sair


def mostrar_menu():
    print()
    print('=== Gestão de Clientes ===')
    print('1 - Inserir cliente')
    print('2 - Eliminar cliente')
    print('3 - Listar cliente')
    print('4 - Listar todos')
    print('5 - Inserir fatura')
    print('6 - Eliminar fatura')
    print('7 - Sair')


def pedir_opcao():
    opcao = input('Opção: ')
    while opcao not in ('1', '2', '3', '4', '5', '6', '7'):
        opcao = input('Opção inválida. Opção: ')
    return opcao


def pedir_nif():
    nif = input('NIF: ')
    while not (nif.isdigit() and len(nif) == 9):
        nif = input('NIF inválido (9 dígitos): ')
    return nif


def inserir_cliente(clientes):
    nif = pedir_nif()
    if nif in clientes:
        print('Já existe um cliente com esse NIF!')
    else:
        clientes[nif] = {'nome': input('Nome: '),
                         'morada': input('Morada: '),
                         'telefone': input('Telefone: '),
                         'email': input('Email: '),
                         'faturas': {}}
        print('Cliente inserido.')
    return clientes


def eliminar_cliente(clientes):
    nif = pedir_nif()
    if nif in clientes:
        del clientes[nif]
        print('Cliente eliminado.')
    else:
        print('Cliente inexistente!')
    return clientes


def mostrar_cliente(nif, dados):
    print(f'NIF: {nif}')
    print(f'  Nome: {dados["nome"]}')
    print(f'  Morada: {dados["morada"]}')
    print(f'  Telefone: {dados["telefone"]}')
    print(f'  Email: {dados["email"]}')
    total = 0
    print('  Faturas em pagamento:')
    for numero, valor in dados['faturas'].items():
        print(f'    N.º {numero}: {valor:.2f} €')
        total += valor
    print(f'  Total em dívida: {total:.2f} €')


def listar_cliente(clientes):
    nif = pedir_nif()
    if nif in clientes:
        mostrar_cliente(nif, clientes[nif])
    else:
        print('Cliente inexistente!')


def listar_todos(clientes):
    if len(clientes) == 0:
        print('Não há clientes.')
    for nif in clientes:
        mostrar_cliente(nif, clientes[nif])


def inserir_fatura(clientes):
    nif = pedir_nif()
    if nif in clientes:
        numero = input('Número da fatura: ')
        if numero in clientes[nif]['faturas']:
            print('Essa fatura já existe!')
        else:
            clientes[nif]['faturas'][numero] = float(input('Valor: '))
            print('Fatura inserida.')
    else:
        print('Cliente inexistente!')
    return clientes


def eliminar_fatura(clientes):
    nif = pedir_nif()
    if nif in clientes:
        numero = input('Número da fatura: ')
        if numero in clientes[nif]['faturas']:
            del clientes[nif]['faturas'][numero]
            print('Fatura eliminada.')
        else:
            print('Fatura inexistente!')
    else:
        print('Cliente inexistente!')
    return clientes


def programa():
    clientes = {}
    mostrar_menu()
    opcao = pedir_opcao()
    while opcao != '7':
        if opcao == '1':
            clientes = inserir_cliente(clientes)
        elif opcao == '2':
            clientes = eliminar_cliente(clientes)
        elif opcao == '3':
            listar_cliente(clientes)
        elif opcao == '4':
            listar_todos(clientes)
        elif opcao == '5':
            clientes = inserir_fatura(clientes)
        elif opcao == '6':
            clientes = eliminar_fatura(clientes)
        mostrar_menu()
        opcao = pedir_opcao()
    print('Adeus!')


programa()
