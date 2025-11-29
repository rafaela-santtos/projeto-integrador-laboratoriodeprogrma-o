#Sistema de controle de estoque de salão de beleza#

estoque = []
#Função para cadastrar novo produto#
def cadastrar_produto():
    nome = input('Nome do produto: ')
    tipo = input ( 'Tipo de medida ( u = unidade/ m = ml / g = gramas): ').lower()
    quantidade = float(input('Quantidade inicial:'))
    preco = input('Preço do produto (R$): ').replace(',','.')
    preco = float(preco)
    validade = input('Data de validade (DD/MM/AAAA): ' )
    produto = {'nome': nome, 'tipo': tipo, 'quantidade': quantidade, 'preço': preco, 'validade' : validade}
    estoque.append(produto)
    print(f"(Produto '{nome}' cadastrado com sucesso!\n")

#Função para listar estoque#
def listar_estoque():
    print("\n---Estoque Atual ---")
    if not estoque:
        print('Nenhum produto cadastrado ainda.')
    else:
        for p in estoque:
            if p['tipo'] =='u':
                 medida = 'unid.'
            elif p['tipo']=='m':
                 medida = 'ml'
            else:
                 medida = 'g'
            
            print(f"{p['nome']} - {p['quantidade']} {medida} - Validade: {p['validade']}")
    print('--------------------------\n')
                            
#Função para registrar entrada de produtos#
def entrada_estoque():
    nome = input('Nome do produto que será adicionado: ')
    quantidade = float(input('Quantidade adicionada do produto (Digite apenas os números): '))
    
    for p in estoque:
        if p['nome'].lower() == nome.lower():
            p['quantidade'] += quantidade
            medida = 'unid.' if p['tipo'] == 'u' else 'ml' if p['tipo'] == 'm' else 'g'
            print(f"\n Entrada registrada! Novo total: {p['quantidade']} {medida}\n")
            return
    if not produto_encontrado:
        print('\n Produto não encontrado!\n')

#Função para registrar saída de produtos#
def saida_estoque():
    nome = input('Nome do produto usado/vendido: ')
    quantidade = float(input('Quantidade usada do produto (Digite apenas os números): '))
    lotes = [p for p in estoque if p['nome'].lower() == nome.lower()]
    if not lotes:
        print("\n Produto não encontrado!\n")
        return
    lotes.sort(key=lambda x: x['validade'])
    restante = quantidade
    for lote in lotes:
        if restante <= 0:
            break
        if lote['quantidade'] >= restante:
           lote['quantidade'] -= restante
           print(f"\n Saída registrada! {restante} retirado do lote com validade {lote['validade']}.")
           restante = 0
        else:
           print(f"\n Lote {lote['validade']} esgotado ({lote['quantidade']} removido).")
           restante -= lote['quantidade']
           lote['quantidade'] = 0
    estoque[:] = [p for p in estoque if p['quantidade'] > 0]
    
    print(f"\n Operação concluída.\n")

#Função para excluir produto do estoque#
def excluir_produto():
    nome = input('Digite o nome do produto que deseja excluir: ')
    for p in estoque:
        if p['nome'].lower() == nome.lower():
            estoque.remove(p)
            print(f"\n Produto '{nome}' removido com sucesso!\n")
            return
    print("\n Produto não encontrado!\n")
    
#Menu principal#
while True:
    print('======  MENU PRINCIPAL  ======')
    print('1. CADASTRAR PRODUTO')
    print('2. LISTA DO ESTOQUE')
    print('3. ENTRADA DE PRODUTO')
    print('4. SAÍDA DE PRODUTO')
    print('5. EXCLUIR PRODUTO')
    print('6. SAIR')
    print('=========================================')

    opcao = input('Escolha uma opção')

    if opcao == '1':
        cadastrar_produto()
    elif opcao == '2':
        listar_estoque()
    elif opcao == '3':
        entrada_estoque()
    elif opcao == '4':
        saida_estoque()
    elif opcao == '5':
        excluir_produto()
    elif opcao == '6':
        print("\n Saindo do sistema. Até logo!")
        break
    else:
        print("\n Opção inválida!\n")
        


        

