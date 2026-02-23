from colorama import Fore,Style

produtos = [

]

def menu():
    print(f'{"SISTEMA DE ESTOQUE":^60}')
    print('-=-'*20)

    print('[ 1 ]', Fore.CYAN + 'CADASTRAR PRODUTO',Style.RESET_ALL)
    print('[ 2 ]', Fore.CYAN + 'ATUALIZAR PREÇO',Style.RESET_ALL)
    print('[ 3 ]', Fore.CYAN + 'ATUALIZAR ESTOQUE',Style.RESET_ALL)
    print('[ 4 ]', Fore.CYAN + 'LISTAR PRODUTOS',Style.RESET_ALL)
    print('[ 5 ]', Fore.CYAN + 'REMOVER PRODUTOS',Style.RESET_ALL)
    print('[ 6 ]', Fore.CYAN + 'VALOR TOTAL DO ESTOQUE',Style.RESET_ALL)
    print('[ 7 ]', Fore.CYAN + 'FINALIZAR',Style.RESET_ALL)
    
    while True:
        try: 
            opc = int(input('Digite uma opção: '))
            if opc > 7 or opc < 1:
                print('Digite uma das opções válidas!')
                continue
            break
        except ValueError:
            print('Você não digitou um valor válido! Por favor, digite novamente.')
            continue
    return opc

def add_product():
    print('-=-'*20)
    while True:
        try:
            id_digitado = int(input('Digite o ID do produto: '))
            id_existe = False
            for produto in produtos:
                if produto['id'] == id_digitado:
                    print(Fore.RED + 'Esse ID já consta no sistema!',Style.RESET_ALL)
                    id_existe = True
                    break
            if id_existe:
                continue

            new_item = {'id': id_digitado}
            break
        except ValueError:
            print(Fore.LIGHTRED_EX + 'Digite somente números no ID.',Style.RESET_ALL)
            continue
    new_item['nome'] = str(input('Digite o NOME do produto: ')).capitalize()
    new_item['preco'] = float(input('Digite o PREÇO do produto: R$ '))
 
    while True:
        try:
            new_item['estoque'] = int(input('Digite a QUANTIDADE em estoque: '))
            break
        except ValueError:
            print('Digite somente números no ESTOQUE.')
            continue
    produtos.append(new_item)
    print(Fore.GREEN + 'Produto adicionado com sucesso!',Style.RESET_ALL)
    print('-=-'*20)

def listar():
    print('-=-'*20)
    if not produtos:
        print(Fore.LIGHTRED_EX + 'Nenhum item foi listado ainda!',Style.RESET_ALL)
        print('-=-'*20)
        return

    for produto in produtos:
        print(f"ID: {produto['id']}")
        print(f"NOME: {produto['nome']}")
        print(f"PREÇO: R${produto['preco']:.2f}")
        print(f"ESTOQUE: {produto['estoque']}")
        print('-=-'*20)

def atualizar_estoque():
    print('-=-'*20)
    if not produtos:
        print(Fore.LIGHTRED_EX + 'Nenhum item foi listado ainda!',Style.RESET_ALL)
        print('-=-'*20)
        return

    for indice,produto in enumerate(produtos):
        print(f"{indice}) NOME: {produto['nome']}")
        print(f"ESTOQUE: {produto['estoque']}")

    print('-=-'*20)

    while True:
        try:
            opc = int(input('Digite o índice do produto que deseja alterar o estoque: '))
            if opc < 0 or opc >= len(produtos):
                print(Fore.RED + 'O valor digitado não existe.',Style.RESET_ALL)
                continue
            produtos[opc]['estoque'] = int(input('Digite a NOVA quantidade de estoque: '))
            print(Fore.GREEN + 'Estoque alterado com sucesso!',Style.RESET_ALL)
            print('-=-'*20)
            break
        except ValueError:
            print(Fore.RED + 'Você digitou um valor inválido!',Style.RESET_ALL)
            continue

def remover_produto():
    print('-=-'*20)
    if not produtos:
        print(Fore.LIGHTRED_EX + 'Nenhum item foi listado ainda!',Style.RESET_ALL)
        return

    for indice,produto in enumerate(produtos):
        print(f"{indice}) NOME: {produto['nome']}")
    
    while True:
        try:
            opc = int(input('Digite o índice do produto que deseja REMOVER: '))
            if opc < 0 or opc >= len(produtos):
                print(Fore.RED + 'O valor digitado não existe.',Style.RESET_ALL)
                continue
            del produtos[opc]
            print(Fore.GREEN + 'Produto removido com sucesso!',Style.RESET_ALL)
            break
        except ValueError:
            print(Fore.RED + 'Você digitou um valor inválido!',Style.RESET_ALL)

def atualizar_preco():
    print('-=-'*20)
    if not produtos:
        print(Fore.LIGHTRED_EX + 'Nenhum item foi listado ainda!',Style.RESET_ALL)
        return
    
    for indice, produto in enumerate(produtos):
        print(f"{indice}) NOME: {produto['nome']}")
        print(f"PREÇO: R${produto['preco']}")
    
    while True:
        try:
            opc = int(input('Digite o índice do produto que deseja alterar o PREÇO: '))
            if opc < 0 or opc >= len(produtos):
                print(Fore.RED + 'O valor digitado não existe.',Style.RESET_ALL)
                continue
            produtos[opc]['preco'] = float(input('Digite o NOVO preço do produto selecionado: R$'))
            print(Fore.GREEN + 'Preço alterado com sucesso!',Style.RESET_ALL)
            print('-=-'*20)
            break
        except ValueError:
            print(Fore.RED + 'Você digitou um valor inválido!',Style.RESET_ALL)
            continue

def total_estoque():
    print('-=-'*20)
    if not produtos:
        print(Fore.LIGHTRED_EX + 'Nenhum item foi listado ainda!',Style.RESET_ALL)
        return
    
    total = 0

    for produto in produtos:
        total += produto['estoque'] * produto['preco']

    print('O valor total de produtos em ESTOQUE é de:',Fore.GREEN + f'R${total}.',Style.RESET_ALL)
    
    while True:
        opc = str(input('Você deseja salvar essa informação? [S/N]: ')).upper()
        if opc == 'S':
            print(Fore.LIGHTGREEN_EX + 'Informação salva com sucesso!',Style.RESET_ALL)
            print('-=-'*20)
            return total
        elif opc == 'N':
            break
        else:
            print(Fore.RED + 'Digite somente S ou N!',Style.RESET_ALL)
            continue

while True:
    opc = menu()

    match opc:
        case 1:
            add_product()
        case 2:
            atualizar_preco()
        case 3:
            atualizar_estoque()
        case 4:
            listar()
        case 5:
            remover_produto()
        case 6:
            total_estoque()
        case 7:
            print('-=-'*20)
            print(Fore.RED + f'{"Finalizando!...":^60}',Style.RESET_ALL)
            print('-=-'*20)
            break
    